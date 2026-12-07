import { useEffect, useState } from 'react';
import { AlertTriangle, HelpCircle, X } from 'lucide-react';
import { resolveConfirm, subscribeConfirm, type ConfirmRequest } from '../../services/feedback';

export function ConfirmDialog() {
  const [request, setRequest] = useState<ConfirmRequest | null>(null);

  useEffect(() => subscribeConfirm(setRequest), []);

  useEffect(() => {
    if (!request) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        e.preventDefault();
        e.stopPropagation();
        resolveConfirm(request.id, false);
      } else if (e.key === 'Enter') {
        e.preventDefault();
        e.stopPropagation();
        resolveConfirm(request.id, true);
      }
    };
    window.addEventListener('keydown', onKeyDown, true);
    return () => window.removeEventListener('keydown', onKeyDown, true);
  }, [request]);

  if (!request) return null;

  const isDanger = Boolean(request.danger);
  const title = request.title ?? (isDanger ? 'Xác nhận thao tác' : 'Xác nhận');
  const confirmLabel = request.confirmLabel ?? (isDanger ? 'Xoá / Tiếp tục' : 'Xác nhận');
  const cancelLabel = request.cancelLabel ?? 'Huỷ';

  return (
    <div
      className="fixed inset-0 z-[100] flex items-center justify-center bg-black/70 backdrop-blur-sm p-4"
      role="dialog"
      aria-modal="true"
      aria-label={title}
      onClick={(e) => {
        if (e.target === e.currentTarget) resolveConfirm(request.id, false);
      }}
    >
      <div className="w-full max-w-md rounded-xl border border-white/10 bg-surface-panel shadow-2xl overflow-hidden text-xs text-zinc-200">
        <div className="flex items-center justify-between px-4 py-3 border-b border-white/[0.06] bg-surface-toolbar">
          <div className="flex items-center gap-2 font-medium text-zinc-100">
            {isDanger ? (
              <AlertTriangle className="w-4 h-4 text-red-400 shrink-0" />
            ) : (
              <HelpCircle className="w-4 h-4 text-amber-400 shrink-0" />
            )}
            <span>{title}</span>
          </div>
          <button
            type="button"
            onClick={() => resolveConfirm(request.id, false)}
            className="text-zinc-500 hover:text-zinc-200 p-1 rounded hover:bg-white/[0.06] transition-colors"
            aria-label="Đóng hộp thoại xác nhận"
          >
            <X className="w-3.5 h-3.5" />
          </button>
        </div>

        <div className="px-4 py-4 text-zinc-300 leading-relaxed whitespace-pre-wrap break-words">
          {request.message}
        </div>

        <div className="flex items-center justify-end gap-2 px-4 py-3 border-t border-white/[0.06] bg-surface-modal">
          <button
            type="button"
            onClick={() => resolveConfirm(request.id, false)}
            className="px-3 py-1.5 rounded border border-white/10 text-zinc-300 hover:text-zinc-100 hover:bg-white/[0.05] transition-colors"
          >
            {cancelLabel}
          </button>
          <button
            type="button"
            onClick={() => resolveConfirm(request.id, true)}
            autoFocus
            className={`px-3 py-1.5 rounded font-medium transition-colors ${
              isDanger
                ? 'bg-red-500/20 border border-red-500/40 text-red-200 hover:bg-red-500/30'
                : 'bg-amber-500/20 border border-amber-500/40 text-amber-200 hover:bg-amber-500/30'
            }`}
          >
            {confirmLabel}
          </button>
        </div>
      </div>
    </div>
  );
}
