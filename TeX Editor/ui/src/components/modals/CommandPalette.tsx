import React, { useEffect, useMemo, useState } from 'react';
import {
  Boxes,
  Cpu,
  Download,
  Flame,
  FolderOpen,
  Layers,
  Navigation,
  PanelLeft,
  Palette,
  Play,
  Plus,
  RefreshCw,
  Search,
  Sparkles,
  Stethoscope,
  Trash2,
  TriangleAlert,
} from 'lucide-react';
import { ALL_SNIPPETS } from '../../data/snippets';
import { ENGINES } from '../../data/engines';
import type { CompilationScope, TeXEngine } from '../../types';

interface CommandItem {
  id: string;
  group: string;
  label: string;
  shortcut?: string;
  icon: React.ReactNode;
  action: () => void;
}

interface CommandPaletteProps {
  onClose: () => void;
  onCompile: () => void;
  onSelectEngine: (engine: TeXEngine) => void;
  onSelectScope: (scope: CompilationScope) => void;
  onExportPdf: () => void;
  onRebuildFmt: () => void;
  onPurgeCache: () => void;
  onInsertSnippet: (code: string) => void;
  onForwardSearch: () => void;
  onOpenDiagnostics: () => void;
  onToggleOverfull: () => void;
  onOpenWorkspace: () => void;
  onCreateProject: () => void;
  onOpenStyles: () => void;
  onOpenLibrary: () => void;
  onToggleSidebar: () => void;
}

const fold = (s: string) =>
  s
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/đ/gi, 'd')
    .toLowerCase();

/** Ctrl+K: every command of the app, searchable (accents optional). Mount only while open. */
export const CommandPalette: React.FC<CommandPaletteProps> = (p) => {
  const [query, setQuery] = useState('');
  const [selected, setSelected] = useState(0);

  const commands = useMemo<CommandItem[]>(
    () => [
      { id: 'compile', group: 'Biên dịch', label: 'Biên dịch ngay', shortcut: 'Ctrl+Enter', icon: <Play size={14} className="text-indigo-400" />, action: p.onCompile },
      { id: 'scope-full', group: 'Biên dịch', label: 'Phạm vi: toàn bộ tài liệu', icon: <Layers size={14} className="text-zinc-400" />, action: () => p.onSelectScope('full') },
      { id: 'scope-focus', group: 'Biên dịch', label: 'Phạm vi: chỉ khối dưới con trỏ', shortcut: 'Alt+Enter', icon: <Flame size={14} className="text-amber-400" />, action: () => p.onSelectScope('focus') },
      ...ENGINES.map((e) => ({
        id: `engine-${e.id}`,
        group: 'Biên dịch',
        label: `Động cơ: ${e.label} — ${e.desc}`,
        icon: <Cpu size={14} className="text-indigo-400" />,
        action: () => p.onSelectEngine(e.id),
      })),
      { id: 'export', group: 'Biên dịch', label: 'Xuất PDF', shortcut: 'Ctrl+Shift+E', icon: <Download size={14} className="text-zinc-300" />, action: p.onExportPdf },
      { id: 'diagnostics', group: 'Biên dịch', label: 'Bảng chẩn đoán lỗi', shortcut: 'Ctrl+Shift+D', icon: <Stethoscope size={14} className="text-amber-400" />, action: p.onOpenDiagnostics },
      { id: 'overfull', group: 'Biên dịch', label: 'Bật/tắt tô vùng tràn lề (overfull \\hbox)', icon: <TriangleAlert size={14} className="text-amber-400" />, action: p.onToggleOverfull },
      { id: 'rebuild-fmt', group: 'Biên dịch', label: 'Dựng lại .fmt và biên dịch', icon: <RefreshCw size={14} className="text-emerald-400" />, action: p.onRebuildFmt },
      { id: 'purge', group: 'Biên dịch', label: 'Xóa bộ nhớ đệm biên dịch (.aux, .fmt)', icon: <Trash2 size={14} className="text-rose-400" />, action: p.onPurgeCache },

      { id: 'workspace', group: 'Dự án', label: 'Quản lý dự án (mở, nhập, xuất…)', icon: <FolderOpen size={14} className="text-sky-400" />, action: p.onOpenWorkspace },
      { id: 'new-project', group: 'Dự án', label: 'Tạo dự án mới', icon: <Plus size={14} className="text-sky-400" />, action: p.onCreateProject },
      { id: 'styles', group: 'Giao diện & gói', label: 'Phong cách tài liệu', icon: <Palette size={14} className="text-pink-400" />, action: p.onOpenStyles },
      { id: 'library', group: 'Giao diện & gói', label: 'Gói TeX (.sty): xem lệnh, sửa, tạo mới', shortcut: 'Ctrl+L', icon: <Boxes size={14} className="text-purple-400" />, action: p.onOpenLibrary },

      { id: 'sidebar', group: 'Hiển thị', label: 'Ẩn/hiện thanh bên', shortcut: 'Ctrl+B', icon: <PanelLeft size={14} className="text-zinc-400" />, action: p.onToggleSidebar },
      { id: 'forward', group: 'Hiển thị', label: 'Tìm vị trí con trỏ trong PDF (SyncTeX)', icon: <Navigation size={14} className="text-indigo-400" />, action: p.onForwardSearch },

      ...ALL_SNIPPETS.map((s) => ({
        id: `snip-${s.id}`,
        group: `Chèn · ${s.group}`,
        label: `Chèn ${s.label.toLowerCase()} (${s.hint})`,
        icon: <Sparkles size={14} className="text-cyan-400" />,
        action: () => p.onInsertSnippet(s.code),
      })),
    ],
    [p]
  );

  const filtered = useMemo(() => {
    const q = fold(query.trim());
    if (!q) return commands;
    return commands.filter((c) => fold(`${c.label} ${c.group}`).includes(q));
  }, [commands, query]);

  const run = (cmd: CommandItem | undefined) => {
    if (!cmd) return;
    p.onClose();
    cmd.action();
  };

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') p.onClose();
      else if (e.key === 'ArrowDown') {
        e.preventDefault();
        setSelected((i) => (i + 1) % Math.max(1, filtered.length));
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        setSelected((i) => (i - 1 + filtered.length) % Math.max(1, filtered.length));
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [filtered.length, p]);

  return (
    <div className="fixed inset-0 z-50 flex items-start justify-center pt-24 bg-black/60 backdrop-blur-sm select-none">
      <div className="fixed inset-0" onClick={p.onClose} />
      <div
        role="dialog"
        aria-modal="true"
        aria-label="Bảng lệnh"
        className="relative w-full max-w-xl rounded-xl bg-surface-toolbar border border-white/[0.1] shadow-2xl overflow-hidden flex flex-col z-10"
      >
        <div className="h-12 border-b border-white/[0.08] px-4 flex items-center gap-3 bg-[#0D0D10]">
          <Search size={16} className="text-zinc-500 shrink-0" />
          <input
            autoFocus
            value={query}
            onChange={(e) => {
              setQuery(e.target.value);
              setSelected(0);
            }}
            onKeyDown={(e) => {
              if (e.key === 'Enter') {
                e.preventDefault();
                run(filtered[selected]);
              }
            }}
            placeholder="Gõ tên lệnh: biên dịch, xuất, phong cách, bảng, tikz…"
            className="flex-1 bg-transparent outline-none text-xs text-zinc-100 placeholder-zinc-500"
          />
          <kbd className="text-[10px] font-mono px-1.5 py-0.5 rounded bg-white/[0.06] text-zinc-400">Esc</kbd>
        </div>

        <div className="max-h-96 overflow-y-auto p-1.5 space-y-0.5">
          {filtered.length === 0 ? (
            <div className="px-4 py-8 text-center text-zinc-500 text-xs">Không tìm thấy lệnh phù hợp.</div>
          ) : (
            filtered.map((cmd, idx) => (
              <button
                key={cmd.id}
                onClick={() => run(cmd)}
                onMouseEnter={() => setSelected(idx)}
                className={`w-full px-3 py-1.5 rounded-lg flex items-center justify-between text-left ${
                  idx === selected ? 'bg-indigo-600/20 text-white' : 'text-zinc-300'
                }`}
              >
                <span className="flex items-center gap-2.5 min-w-0">
                  {cmd.icon}
                  <span className="flex flex-col min-w-0">
                    <span className="text-xs font-medium truncate">{cmd.label}</span>
                    <span className="text-[10px] text-zinc-500">{cmd.group}</span>
                  </span>
                </span>
                {cmd.shortcut && (
                  <kbd className="text-[10px] font-mono px-1.5 py-0.5 rounded bg-black/40 text-zinc-400 border border-white/[0.06] shrink-0">
                    {cmd.shortcut}
                  </kbd>
                )}
              </button>
            ))
          )}
        </div>

        <div className="h-8 border-t border-white/[0.06] px-3 bg-[#0D0D10] flex items-center gap-3 text-[10px] text-zinc-500">
          <span>↑↓ Chọn</span>
          <span>Enter Chạy</span>
          <span>Esc Đóng</span>
        </div>
      </div>
    </div>
  );
};
