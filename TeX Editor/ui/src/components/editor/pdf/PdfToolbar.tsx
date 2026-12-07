import React from 'react';
import { ChevronLeft, ChevronRight, FileText, Zap, ZoomIn, ZoomOut } from 'lucide-react';
import type { CompilationScope } from '../../../types';

interface PdfToolbarProps {
  viewMode: 'pdf' | 'canvas';
  onViewModeChange: (mode: 'pdf' | 'canvas') => void;
  scope: CompilationScope;
  buildTimeMs: number;
  currentPage: number;
  totalPages: number;
  onPageChange: (page: number) => void;
  zoom: number;
  onZoomChange: React.Dispatch<React.SetStateAction<number>>;
}

export const PdfToolbar: React.FC<PdfToolbarProps> = ({
  viewMode,
  onViewModeChange,
  scope,
  buildTimeMs,
  currentPage,
  totalPages,
  onPageChange,
  zoom,
  onZoomChange,
}) => (
  <div className="h-[34px] bg-surface-toolbar border-b border-white/[0.08] px-2.5 flex items-center justify-between text-xs text-zinc-300 z-10 shrink-0">
    <div className="flex items-center gap-2">
      <div className="flex items-center bg-black/40 rounded p-0.5 border border-white/[0.08]">
        <button
          onClick={() => onViewModeChange('pdf')}
          title="Xem PDF thật (Biên dịch bởi TeX Live)"
          className={`flex items-center gap-1 px-2 py-0.5 rounded text-[10px] font-medium transition-colors ${
            viewMode === 'pdf' ? 'bg-indigo-600 text-white shadow-sm' : 'text-zinc-400 hover:text-zinc-200'
          }`}
        >
          <FileText size={10} />
          <span>PDF</span>
        </button>
        <button
          onClick={() => onViewModeChange('canvas')}
          title="SyncTeX Canvas (Mô phỏng toạ độ tương tác)"
          className={`flex items-center gap-1 px-2 py-0.5 rounded text-[10px] font-medium transition-colors ${
            viewMode === 'canvas' ? 'bg-indigo-600 text-white shadow-sm' : 'text-zinc-400 hover:text-zinc-200'
          }`}
        >
          <Zap size={10} />
          <span>Canvas</span>
        </button>
      </div>

      <div
        title="SyncTeX đang kích hoạt: Đồng bộ con trỏ 2 chiều giữa Code & PDF"
        className="flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-[10px] font-mono text-emerald-300 select-none"
      >
        <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
        <span>SyncTeX</span>
      </div>

      {scope === 'focus' && (
        <span className="font-mono text-[10px] px-1.5 py-0.5 rounded bg-emerald-500/15 text-emerald-300 border border-emerald-500/25">
          Instant ({buildTimeMs}ms)
        </span>
      )}
    </div>

    <div className="flex items-center gap-1.5">
      <div className="flex items-center bg-black/30 rounded px-1 py-0.5 border border-white/[0.06]">
        <button
          onClick={() => onPageChange(Math.max(1, currentPage - 1))}
          disabled={currentPage <= 1}
          title="Trang trước"
          className="p-0.5 rounded hover:bg-white/[0.1] text-zinc-400 hover:text-zinc-200 disabled:opacity-30"
        >
          <ChevronLeft size={12} />
        </button>
        <span className="font-mono text-[10px] text-zinc-400 px-1 select-none">
          {currentPage}/{totalPages}
        </span>
        <button
          onClick={() => onPageChange(Math.min(totalPages, currentPage + 1))}
          disabled={currentPage >= totalPages}
          title="Trang sau"
          className="p-0.5 rounded hover:bg-white/[0.1] text-zinc-400 hover:text-zinc-200 disabled:opacity-30"
        >
          <ChevronRight size={12} />
        </button>
      </div>

      <div className="flex items-center bg-black/30 rounded border border-white/[0.06] p-0.5">
        <button
          onClick={() => onZoomChange((z) => Math.max(0.6, z - 0.1))}
          title="Thu nhỏ (-10%)"
          className="p-0.5 rounded hover:bg-white/[0.1] text-zinc-400 hover:text-zinc-200"
        >
          <ZoomOut size={11} />
        </button>
        <button
          onClick={() => onZoomChange(1.0)}
          title="Click để reset về 100%"
          className="font-mono text-[10px] px-1.5 text-zinc-300 hover:text-indigo-300 transition-colors"
        >
          {Math.round(zoom * 100)}%
        </button>
        <button
          onClick={() => onZoomChange((z) => Math.min(2.0, z + 0.1))}
          title="Phóng to (+10%)"
          className="p-0.5 rounded hover:bg-white/[0.1] text-zinc-400 hover:text-zinc-200"
        >
          <ZoomIn size={11} />
        </button>
      </div>
    </div>
  </div>
);
