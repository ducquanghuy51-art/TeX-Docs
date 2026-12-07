export type ToastTone = 'info' | 'success' | 'error';

export interface ToastItem {
  id: number;
  message: string;
  tone: ToastTone;
}

export interface ConfirmOptions {
  title?: string;
  message: string;
  confirmLabel?: string;
  cancelLabel?: string;
  danger?: boolean;
}

export interface ConfirmRequest extends ConfirmOptions {
  id: number;
}

type ToastListener = (items: ToastItem[]) => void;
type ConfirmListener = (request: ConfirmRequest | null) => void;

let nextToastId = 1;
let nextConfirmId = 1;
let toasts: ToastItem[] = [];
const toastListeners = new Set<ToastListener>();

interface PendingConfirm {
  request: ConfirmRequest;
  resolve: (accepted: boolean) => void;
}

const confirmQueue: PendingConfirm[] = [];
const confirmListeners = new Set<ConfirmListener>();

function emitToasts() {
  for (const listener of toastListeners) {
    listener(toasts);
  }
}

function emitConfirm() {
  const current = confirmQueue[0]?.request ?? null;
  for (const listener of confirmListeners) {
    listener(current);
  }
}

export function notify(message: string, tone: ToastTone = 'info', durationMs = 4500): number {
  const id = nextToastId++;
  toasts = [...toasts, { id, message, tone }];
  emitToasts();
  if (durationMs > 0) {
    window.setTimeout(() => {
      dismissToast(id);
    }, durationMs);
  }
  return id;
}

export function dismissToast(id: number): void {
  const next = toasts.filter((t) => t.id !== id);
  if (next.length !== toasts.length) {
    toasts = next;
    emitToasts();
  }
}

export function subscribeToasts(listener: ToastListener): () => void {
  toastListeners.add(listener);
  listener(toasts);
  return () => {
    toastListeners.delete(listener);
  };
}

export function confirmAction(options: ConfirmOptions | string): Promise<boolean> {
  const normalized: ConfirmOptions = typeof options === 'string' ? { message: options } : options;
  return new Promise<boolean>((resolve) => {
    confirmQueue.push({
      request: {
        id: nextConfirmId++,
        ...normalized,
      },
      resolve,
    });
    if (confirmQueue.length === 1) {
      emitConfirm();
    }
  });
}

export function resolveConfirm(id: number, accepted: boolean): void {
  const head = confirmQueue[0];
  if (!head || head.request.id !== id) return;
  confirmQueue.shift();
  head.resolve(accepted);
  emitConfirm();
}

export function subscribeConfirm(listener: ConfirmListener): () => void {
  confirmListeners.add(listener);
  listener(confirmQueue[0]?.request ?? null);
  return () => {
    confirmListeners.delete(listener);
  };
}
