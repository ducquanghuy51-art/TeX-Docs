import { useEffect, useState } from 'react';
import { CheckCircle2, Info, AlertTriangle, X } from 'lucide-react';
import { dismissToast, subscribeToasts, type ToastItem, type ToastTone } from '../../services/feedback';

const TONE_CLASSES: Record<ToastTone, string> = {
  info: 'border-zinc-700/80 bg-surface-toolbar/95 text-zinc-200',
  success: 'border-emerald-500/35 bg-surface-toolbar/95 text-emerald-200',
  error: 'border-red-500/40 bg-surface-toolbar/95 text-red-200',
};

function ToastIcon({ tone }: { tone: ToastTone }) {
  if (tone === 'success') return <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />;
  if (tone === 'error') return <AlertTriangle className="w-4 h-4 text-red-400 shrink-0 mt-0.5" />;
  return <Info className="w-4 h-4 text-amber-400 shrink-0 mt-0.5" />;
}

export function ToastContainer() {
  const [items, setItems] = useState<ToastItem[]>([]);

  useEffect(() => subscribeToasts(setItems), []);

  if (items.length === 0) return null;

  return (
    <div
      className="fixed bottom-9 right-4 z-[90] flex flex-col gap-2 max-w-sm w-full pointer-events-none"
      aria-live="polite"
      aria-atomic="false"
    >
      {items.map((item) => (
        <div
          key={item.id}
          role="status"
          className={`pointer-events-auto flex items-start gap-2.5 px-3 py-2.5 rounded-lg border shadow-2xl backdrop-blur-md text-xs ${TONE_CLASSES[item.tone]}`}
        >
          <ToastIcon tone={item.tone} />
          <p className="flex-1 leading-relaxed whitespace-pre-wrap break-words">{item.message}</p>
          <button
            type="button"
            onClick={() => dismissToast(item.id)}
            className="text-zinc-500 hover:text-zinc-200 p-0.5 rounded transition-colors shrink-0"
            aria-label="Đóng thông báo"
          >
            <X className="w-3.5 h-3.5" />
          </button>
        </div>
      ))}
    </div>
  );
}
