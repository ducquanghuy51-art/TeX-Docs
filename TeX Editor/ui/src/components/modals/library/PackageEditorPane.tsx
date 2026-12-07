import React from 'react';
import { BookOpen, Check, ListTree, Plus, RotateCcw, Save, Search, SquareCode, Trash2 } from 'lucide-react';
import type { DemoProject } from '../../../data/demoProjects';
import type { CatalogItem, PackageSummary } from '../../../data/packageCatalog';
import { PackageCommands } from '../../menus/PackageCommands';
import type { BuiltinPackageItem } from '../../../types';

export type LibraryTab = 'commands' | 'code';

export interface PackageDoc {
  file: string | null;
  original: string;
  code: string;
}

interface PackageEditorPaneProps {
  creating: boolean;
  newName: string;
  onNewNameChange: (name: string) => void;
  selected: string | null;
  description: string;
  summary: PackageSummary;
  guide: DemoProject | null;
  onOpenGuide: (guide: DemoProject) => void;
  pkgName: string;
  isActive: boolean;
  onToggleUsepackage: (name: string, enable: boolean) => void;
  rootFileName: string;
  activeFileName: string;
  tab: LibraryTab;
  onTabChange: (tab: LibraryTab) => void;
  dirty: boolean;
  status: { ok: boolean; text: string } | null;
  cmdQuery: string;
  onCmdQueryChange: (q: string) => void;
  insertedKey: string | null;
  onInsertCommand: (item: CatalogItem) => void;
  pkg?: BuiltinPackageItem;
  doc: PackageDoc | null;
  onDocChange: (doc: PackageDoc) => void;
  busy: boolean;
  onSave: () => void;
  onRemove: () => void;
}

export const PackageEditorPane: React.FC<PackageEditorPaneProps> = ({
  creating,
  newName,
  onNewNameChange,
  selected,
  description,
  summary,
  guide,
  onOpenGuide,
  pkgName,
  isActive,
  onToggleUsepackage,
  rootFileName,
  activeFileName,
  tab,
  onTabChange,
  dirty,
  status,
  cmdQuery,
  onCmdQueryChange,
  insertedKey,
  onInsertCommand,
  pkg,
  doc,
  onDocChange,
  busy,
  onSave,
  onRemove,
}) => (
  <main className="flex-1 min-w-0 flex flex-col">
    <div className="shrink-0 px-5 pt-4 pb-3 border-b border-white/[0.06] space-y-3">
      <div className="flex items-start gap-3">
        <div className="flex-1 min-w-0">
          {creating ? (
            <div className="flex items-center gap-1 font-mono text-base">
              <input
                autoFocus
                value={newName}
                onChange={(e) => onNewNameChange(e.target.value)}
                placeholder="tengoi"
                className="w-56 bg-black/40 border border-indigo-500/50 rounded px-2 py-0.5 text-zinc-100 focus:outline-none"
              />
              <span className="text-zinc-500">.sty</span>
            </div>
          ) : (
            <h2 className="font-mono text-base font-semibold text-zinc-50">{selected}</h2>
          )}
          <p className="mt-1 text-zinc-400 truncate">{description}</p>
          {summary.dependencies.length > 0 && (
            <p className="mt-0.5 text-[10.5px] text-zinc-500 truncate">Cần: {summary.dependencies.join(', ')}</p>
          )}
        </div>
        {guide && (
          <button
            onClick={() => onOpenGuide(guide)}
            title={`Mở dự án hướng dẫn ${guide.pages[0]}–${guide.pages[1]} trang: mọi lệnh của ${selected} kèm ví dụ`}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-md shrink-0 bg-white/[0.06] hover:bg-white/[0.1] border border-white/[0.08] text-zinc-200"
          >
            <BookOpen size={13} /> Mở hướng dẫn
          </button>
        )}
        {!creating && pkgName && (
          <button
            onClick={() => onToggleUsepackage(pkgName, !isActive)}
            title={isActive ? `Bấm để bỏ \\usepackage{${pkgName}} khỏi ${rootFileName}` : `Thêm \\usepackage{${pkgName}} vào ${rootFileName}`}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-md shrink-0 font-medium ${
              isActive
                ? 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30 hover:bg-emerald-500/25'
                : 'bg-indigo-600 hover:bg-indigo-500 text-white'
            }`}
          >
            {isActive ? <Check size={13} /> : <Plus size={13} />}
            {isActive ? 'Đang dùng' : 'Dùng trong tài liệu'}
          </button>
        )}
      </div>

      <div className="flex items-center gap-1">
        {(
          [
            { id: 'commands', label: 'Lệnh', Icon: ListTree, badge: summary.count },
            { id: 'code', label: 'Mã nguồn', Icon: SquareCode, badge: undefined },
          ] as const
        ).map(({ id, label, Icon, badge }) => (
          <button
            key={id}
            onClick={() => onTabChange(id)}
            className={`flex items-center gap-1.5 px-3 py-1 rounded-md ${
              tab === id ? 'bg-white/[0.1] text-zinc-100 font-semibold' : 'text-zinc-400 hover:text-zinc-200 hover:bg-white/[0.05]'
            }`}
          >
            <Icon size={12} />
            {label}
            {badge !== undefined && <span className="text-zinc-500 font-mono">{badge}</span>}
            {id === 'code' && dirty && <span className="w-1.5 h-1.5 rounded-full bg-amber-400" title="Có thay đổi chưa lưu" />}
          </button>
        ))}
        {status && (
          <span className={`ml-3 truncate ${status.ok ? 'text-emerald-400' : 'text-rose-400'}`} title={status.text}>
            {status.text}
          </span>
        )}
      </div>
    </div>

    {tab === 'commands' ? (
      <div className="flex-1 min-h-0 flex flex-col">
        <div className="shrink-0 px-5 py-2 flex items-center gap-3 border-b border-white/[0.04]">
          <div className="relative w-72">
            <Search size={12} className="absolute left-2.5 top-2 text-zinc-500" />
            <input
              value={cmdQuery}
              onChange={(e) => onCmdQueryChange(e.target.value)}
              placeholder="Lọc lệnh, màu, độ dài…"
              className="w-full h-7 pl-7 pr-2 rounded-md bg-black/40 border border-white/[0.1] placeholder:text-zinc-600 focus:outline-none focus:border-indigo-500/60"
            />
          </div>
          <span className="text-[10.5px] text-zinc-500 truncate">
            Bấm <b className="text-zinc-400">Chèn</b> để đưa vào {activeFileName} tại dòng con trỏ
          </span>
        </div>
        {!creating && !isActive && pkgName && (
          <div className="shrink-0 mx-5 mt-3 px-3 py-2 rounded-md bg-amber-500/10 border border-amber-500/20 text-amber-200 flex items-center gap-2">
            Gói chưa được nạp trong {rootFileName}, lệnh chèn vào sẽ báo lỗi khi biên dịch.
            <button onClick={() => onToggleUsepackage(pkgName, true)} className="underline underline-offset-2 hover:text-amber-100">
              Dùng trong tài liệu
            </button>
          </div>
        )}
        <div className="flex-1 overflow-y-auto px-5 py-4">
          <PackageCommands summary={summary} query={cmdQuery} insertedKey={insertedKey} onInsert={onInsertCommand} />
        </div>
      </div>
    ) : (
      <div className="flex-1 min-h-0 flex flex-col">
        <div className="shrink-0 px-5 py-2 flex items-center gap-2 border-b border-white/[0.04]">
          <span className="font-mono text-[10.5px] text-zinc-500 truncate flex-1" title={pkg?.path}>
            {creating ? 'Lưu vào ~/.fasttex/packages' : pkg?.path}
          </span>
          {!creating && pkg && !pkg.isBuiltin && (
            <button onClick={onRemove} className="flex items-center gap-1 px-2 py-1 rounded text-rose-300 hover:bg-rose-500/15">
              <Trash2 size={12} /> Xoá gói
            </button>
          )}
          <button
            onClick={() => doc && onDocChange({ ...doc, code: doc.original })}
            disabled={!dirty || creating}
            className="flex items-center gap-1 px-2 py-1 rounded text-zinc-300 hover:bg-white/[0.06] disabled:opacity-30 disabled:hover:bg-transparent"
          >
            <RotateCcw size={12} /> Hoàn tác
          </button>
          <button
            onClick={onSave}
            disabled={busy || (!dirty && !creating)}
            title="Lưu (Ctrl+S)"
            className="flex items-center gap-1 px-3 py-1 rounded bg-indigo-600 hover:bg-indigo-500 text-white font-semibold disabled:opacity-40"
          >
            <Save size={12} /> {busy ? 'Đang lưu…' : 'Lưu'}
          </button>
        </div>
        <textarea
          value={doc?.code ?? ''}
          onChange={(e) => doc && onDocChange({ ...doc, code: e.target.value })}
          onKeyDown={(e) => {
            if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's') {
              e.preventDefault();
              onSave();
            }
          }}
          spellCheck={false}
          className="flex-1 min-h-0 w-full resize-none bg-surface-base px-5 py-3 font-mono text-[12px] leading-relaxed text-zinc-200 focus:outline-none select-text"
        />
      </div>
    )}
  </main>
);
