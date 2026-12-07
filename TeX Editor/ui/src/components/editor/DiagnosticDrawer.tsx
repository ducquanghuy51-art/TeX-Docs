import React, { useState } from 'react';
import { AlertCircle, AlertTriangle, ExternalLink, Info, Stethoscope, X } from 'lucide-react';
import type { LatexDiagnostic } from '../../types';

interface DiagnosticDrawerProps {
  isOpen: boolean;
  onClose: () => void;
  diagnostics: LatexDiagnostic[];
  onNavigateToLine: (line: number, fileName?: string) => void;
}

type Filter = 'all' | 'errors' | 'warnings';

export const DiagnosticDrawer: React.FC<DiagnosticDrawerProps> = ({ isOpen, onClose, diagnostics, onNavigateToLine }) => {
  const [filter, setFilter] = useState<Filter>('all');

  if (!isOpen) return null;

  const errors = diagnostics.filter((d) => d.severity === 'error');
  const warnings = diagnostics.filter((d) => d.severity === 'warning');
  const shown = filter === 'errors' ? errors : filter === 'warnings' ? warnings : diagnostics;

  const tabs: { id: Filter; label: string; count: number; active: string; icon?: React.ReactNode }[] = [
    { id: 'all', label: 'Tất cả', count: diagnostics.length, active: 'bg-white/[0.08] text-zinc-100' },
    {
      id: 'errors',
      label: 'Lỗi',
      count: errors.length,
      active: 'bg-rose-500/15 text-rose-300',
      icon: <AlertCircle size={10} className="text-rose-400" />,
    },
    {
      id: 'warnings',
      label: 'Cảnh báo',
      count: warnings.length,
      active: 'bg-amber-500/15 text-amber-300',
      icon: <AlertTriangle size={10} className="text-amber-400" />,
    },
  ];

  return (
    <div className="absolute bottom-0 left-0 right-0 h-64 bg-surface-toolbar border-t border-white/[0.1] shadow-2xl z-40 flex flex-col select-none">
      <div className="h-9 border-b border-white/[0.08] px-3 flex items-center justify-between bg-[#0D0D10] shrink-0">
        <div className="flex items-center gap-4">
          <span className="flex items-center gap-1.5 font-medium text-xs text-zinc-200">
            <Stethoscope size={13} className="text-indigo-400" />
            Chẩn đoán biên dịch
          </span>
          <div className="flex items-center gap-1">
            {tabs.map((t) => (
              <button
                key={t.id}
                onClick={() => setFilter(t.id)}
                className={`flex items-center gap-1 px-2 py-0.5 rounded text-[11px] ${
                  filter === t.id ? `${t.active} font-semibold` : 'text-zinc-500 hover:text-zinc-300'
                }`}
              >
                {t.icon}
                {t.label} ({t.count})
              </button>
            ))}
          </div>
        </div>
        <button onClick={onClose} title="Đóng (Ctrl+Shift+D)" className="p-1 rounded hover:bg-white/[0.06] text-zinc-400 hover:text-zinc-200">
          <X size={14} />
        </button>
      </div>

      <div className="flex-1 overflow-y-auto p-2 space-y-1.5">
        {shown.length === 0 ? (
          <div className="h-full flex flex-col items-center justify-center text-xs py-8">
            <span className="text-emerald-400 font-medium mb-1">Không có vấn đề nào</span>
            <span className="text-[11px] text-zinc-500">Lần biên dịch gần nhất không báo lỗi hay cảnh báo.</span>
          </div>
        ) : (
          shown.map((d) => {
            const isError = d.severity === 'error';
            const isBox = d.category === 'box_warning';
            return (
              <div
                key={d.id}
                onClick={() => d.line && onNavigateToLine(d.line, d.file)}
                className={`p-2.5 rounded border cursor-pointer ${
                  isError
                    ? 'bg-rose-950/15 border-rose-500/25 hover:border-rose-500/40'
                    : isBox
                      ? 'bg-amber-950/15 border-amber-500/25 hover:border-amber-500/40'
                      : 'bg-zinc-900 border-white/[0.06] hover:border-white/[0.12]'
                }`}
              >
                <div className="flex items-start justify-between gap-2">
                  <div className="flex items-center gap-1.5">
                    {isError ? (
                      <AlertCircle size={13} className="text-rose-400 shrink-0" />
                    ) : isBox ? (
                      <AlertTriangle size={13} className="text-amber-400 shrink-0" />
                    ) : (
                      <Info size={13} className="text-blue-400 shrink-0" />
                    )}
                    <span className={`text-xs font-semibold ${isError ? 'text-rose-200' : isBox ? 'text-amber-200' : 'text-zinc-200'}`}>
                      {d.message}
                    </span>
                  </div>
                  {d.line && (
                    <span className="font-mono text-[10px] text-zinc-400 shrink-0 flex items-center gap-1 hover:text-indigo-300">
                      {d.file ? `${d.file}:` : 'Dòng '}
                      {d.line}
                      <ExternalLink size={9} />
                    </span>
                  )}
                </div>
                {d.contextSnippet && (
                  <div className="mt-1.5 ml-5 font-mono text-[11px] text-zinc-400 bg-black/40 px-2 py-1 rounded border border-white/[0.04]">
                    {d.contextSnippet}
                  </div>
                )}
                {d.help && (
                  <div className="mt-1 ml-5 text-[11px] text-zinc-400 flex items-center gap-1">
                    <span className="text-indigo-400 font-semibold text-[10px]">Gợi ý:</span>
                    <span>{d.help}</span>
                  </div>
                )}
              </div>
            );
          })
        )}
      </div>
    </div>
  );
};
