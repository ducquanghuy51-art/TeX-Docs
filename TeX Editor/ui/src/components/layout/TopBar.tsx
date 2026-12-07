import React from 'react';
import { AlertTriangle, Check, Database, Download, Flame, Layers, PanelLeftClose, PanelLeftOpen, Play, RefreshCw, Search } from 'lucide-react';
import { DropdownMenu, MenuItem, MenuLabel } from '../ui/DropdownMenu';
import { InsertMenu } from '../menus/InsertMenu';
import { MoreMenu } from '../menus/MoreMenu';
import { FEATURES } from '../../config/features';
import { ENGINES, engineLabel as labelOf } from '../../data/engines';
import type { CompilationScope, SessionInfo, TeXEngine } from '../../types';

interface TopBarProps {
  session: SessionInfo | null;
  isSaving: boolean;
  /** Last save failure; cleared by the next successful save. */
  saveError: string | null;
  engine: TeXEngine;
  onEngineChange: (engine: TeXEngine) => void;
  scope: CompilationScope;
  onScopeChange: (scope: CompilationScope) => void;
  isCompiling: boolean;
  onCompile: () => void;
  onExport: () => void;
  onInsertSnippet: (code: string) => void;
  sidebarOpen: boolean;
  onToggleSidebar: () => void;
  onOpenPalette: () => void;
  onOpenWorkspace: () => void;
  onCreateProject: () => void;
  onOpenStyles: () => void;
  onOpenLibrary: () => void;
  onOpenDiagnostics: () => void;
  onRebuildFmt: () => void;
  onPurgeCache: () => void;
  overfullHighlight: boolean;
  onToggleOverfull: () => void;
}

const DIVIDER = <div className="h-4 w-px bg-white/[0.1] mx-1 shrink-0" />;

/** Single-row app toolbar: project · search · compile · insert · export · more. */
export const TopBar: React.FC<TopBarProps> = (p) => {
  const showSession = !!p.session && (FEATURES.externalMode || p.session.mode === 'project');
  const engineLabel = labelOf(p.engine);

  return (
    <header className="h-[38px] min-h-[38px] w-full px-2 flex items-center gap-1.5 bg-surface-base border-b border-white/[0.08] select-none text-zinc-200 z-30">
      {/* Điều hướng & dự án */}
      <button
        onClick={p.onToggleSidebar}
        title={`${p.sidebarOpen ? 'Ẩn' : 'Hiện'} thanh bên (Ctrl+B)`}
        className="p-1.5 rounded text-zinc-400 hover:text-zinc-100 hover:bg-white/[0.08]"
      >
        {p.sidebarOpen ? <PanelLeftClose size={15} /> : <PanelLeftOpen size={15} />}
      </button>
      <span className="text-xs font-bold tracking-wide text-zinc-100 px-0.5">FastTeX</span>
      {DIVIDER}
      <button
        onClick={p.onOpenWorkspace}
        title={showSession ? `${p.session?.location}\nBấm để quản lý dự án` : 'Mở hoặc tạo dự án'}
        className="flex items-center gap-1.5 px-2 h-[26px] rounded-md hover:bg-white/[0.06] min-w-0 max-w-[280px]"
      >
        <Database size={12} className={showSession ? 'text-sky-400 shrink-0' : 'text-zinc-500 shrink-0'} />
        <span className={`text-xs truncate ${showSession ? 'font-semibold text-zinc-100' : 'text-zinc-500'}`}>
          {showSession ? p.session?.name : 'Chưa mở dự án'}
        </span>
        {showSession &&
          (p.isSaving ? (
            <RefreshCw size={10} className="text-amber-400 animate-spin shrink-0" />
          ) : p.saveError ? (
            <span
              title={`Chưa lưu được thay đổi:\n${p.saveError}`}
              className="flex items-center gap-1 px-1.5 rounded bg-rose-500/15 text-rose-300 text-[10.5px] font-semibold shrink-0"
            >
              <AlertTriangle size={10} /> Chưa lưu
            </span>
          ) : (
            <Check size={11} className="text-emerald-400 shrink-0" />
          ))}
      </button>

      {/* Tìm lệnh */}
      <div className="flex-1 flex justify-center min-w-0 px-2">
        <button
          onClick={p.onOpenPalette}
          title="Tìm và chạy mọi lệnh (Ctrl+K)"
          className="w-full max-w-sm h-[26px] flex items-center gap-2 px-2.5 rounded-md bg-[#131317] hover:bg-[#1A1A22] border border-white/[0.08] text-zinc-500 hover:text-zinc-300"
        >
          <Search size={12} className="shrink-0" />
          <span className="text-[11px] truncate flex-1 text-left">Tìm lệnh…</span>
          <kbd className="text-[9.5px] font-mono text-zinc-500 shrink-0">Ctrl+K</kbd>
        </button>
      </div>

      {/* Biên dịch */}
      <div className="flex items-center shrink-0">
        <button
          onClick={p.onCompile}
          disabled={p.isCompiling}
          title={`Biên dịch ${p.scope === 'focus' ? 'khối dưới con trỏ' : 'toàn bộ tài liệu'} bằng ${engineLabel}\nCtrl+Enter: toàn bộ · Alt+Enter: khối`}
          className="flex items-center gap-1.5 h-[26px] pl-2.5 pr-2 rounded-l-md bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold disabled:opacity-60"
        >
          {p.isCompiling ? <RefreshCw size={11} className="animate-spin" /> : <Play size={11} className="fill-white" />}
          <span>{p.isCompiling ? 'Đang biên dịch' : 'Biên dịch'}</span>
        </button>
        <DropdownMenu
          align="right"
          widthClass="w-60"
          trigger={({ toggle }) => (
            <button
              onClick={toggle}
              title="Chọn động cơ TeX"
              className="h-[26px] px-2 rounded-r-md bg-indigo-700 hover:bg-indigo-600 border-l border-indigo-400/30 text-[11px] font-medium text-indigo-100"
            >
              {engineLabel} ▾
            </button>
          )}
        >
          {(close) => (
            <>
              <MenuLabel>Động cơ TeX</MenuLabel>
              {ENGINES.map((e) => (
                <MenuItem
                  key={e.id}
                  checked={p.engine === e.id}
                  label={e.label}
                  hint={e.desc}
                  close={close}
                  onSelect={() => p.onEngineChange(e.id)}
                />
              ))}
            </>
          )}
        </DropdownMenu>
      </div>

      <div className="flex items-center h-[26px] p-0.5 rounded-md bg-[#16161B] border border-white/[0.08] shrink-0">
        {(
          [
            { id: 'full', label: 'Toàn bộ', Icon: Layers, title: 'Biên dịch toàn bộ tài liệu (Ctrl+Enter)' },
            { id: 'focus', label: 'Khối', Icon: Flame, title: 'Chỉ biên dịch khối dưới con trỏ — rất nhanh (Alt+Enter)' },
          ] as const
        ).map(({ id, label, Icon, title }) => (
          <button
            key={id}
            onClick={() => p.onScopeChange(id)}
            title={title}
            className={`flex items-center gap-1 h-full px-2 rounded text-[11px] font-medium ${
              p.scope === id ? 'bg-white/[0.1] text-zinc-100' : 'text-zinc-500 hover:text-zinc-200'
            }`}
          >
            <Icon size={11} className={p.scope === id ? (id === 'focus' ? 'text-amber-400' : 'text-indigo-300') : ''} />
            {label}
          </button>
        ))}
      </div>

      {DIVIDER}
      <InsertMenu onInsert={p.onInsertSnippet} />
      <button
        onClick={p.onExport}
        title="Xuất PDF ra cạnh tệp dự án (Ctrl+Shift+E)"
        className="flex items-center gap-1.5 h-[26px] px-2 rounded-md bg-[#16161B] hover:bg-[#1E1E25] border border-white/[0.08] text-xs font-medium text-zinc-300 hover:text-zinc-100 shrink-0"
      >
        <Download size={12} />
        <span className="hidden md:inline">Xuất PDF</span>
      </button>
      <MoreMenu
        onOpenWorkspace={p.onOpenWorkspace}
        onCreateProject={p.onCreateProject}
        onOpenStyles={p.onOpenStyles}
        onOpenLibrary={p.onOpenLibrary}
        onRebuildFmt={p.onRebuildFmt}
        onPurgeCache={p.onPurgeCache}
        overfullHighlight={p.overfullHighlight}
        onToggleOverfull={p.onToggleOverfull}
        onOpenDiagnostics={p.onOpenDiagnostics}
      />
    </header>
  );
};
