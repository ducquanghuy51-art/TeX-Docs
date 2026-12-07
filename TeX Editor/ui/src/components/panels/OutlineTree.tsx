import React, { useState } from 'react';
import {
  Bookmark,
  ChevronDown,
  ChevronRight,
  ChevronsDownUp,
  ChevronsUpDown,
  FileCode2,
  Hash,
  HelpCircle,
  Image as ImageIcon,
  Layers,
  Sparkles,
  Table,
} from 'lucide-react';
import type { DocumentOutlineItem } from '../../types';

interface OutlineTreeProps {
  outline: DocumentOutlineItem[];
  rootFileName: string;
  activeFileName: string;
  currentLine: number;
  onNavigateToLine: (line: number, fileName?: string) => void;
  onSelectFile: (fileName: string) => void;
}

const KIND_ICON: Partial<Record<DocumentOutlineItem['kind'], React.ReactNode>> = {
  part: <Layers size={13} className="text-purple-400 shrink-0" />,
  chapter: <Bookmark size={12} className="text-emerald-400 shrink-0" />,
  section: <Hash size={12} className="text-indigo-400 shrink-0" />,
  subsection: <Hash size={11} className="text-zinc-500 shrink-0" />,
  subsubsection: <Hash size={10} className="text-zinc-600 shrink-0" />,
  problem: <HelpCircle size={12} className="text-emerald-400 shrink-0" />,
  tikz: <ImageIcon size={12} className="text-amber-400 shrink-0" />,
  table: <Table size={12} className="text-amber-300 shrink-0" />,
  box: <Sparkles size={12} className="text-cyan-400 shrink-0" />,
};

/** Document structure across the root and its included files; click to jump. */
export const OutlineTree: React.FC<OutlineTreeProps> = ({
  outline,
  rootFileName,
  activeFileName,
  currentLine,
  onNavigateToLine,
  onSelectFile,
}) => {
  const [collapsed, setCollapsed] = useState<Set<string>>(new Set());

  const hasChildren = (index: number): boolean => {
    const current = outline[index];
    const next = outline[index + 1];
    if (!current || !next) return false;
    if (current.kind === 'file') {
      return next.id.startsWith(current.id + '-') || (next.kind !== 'file' && next.fileName === current.title);
    }
    return next.kind !== 'file' && next.fileName === current.fileName && next.level > current.level;
  };

  const isHidden = (index: number): boolean => {
    const item = outline[index];
    if (!item || collapsed.size === 0) return false;

    if (item.kind === 'file') {
      for (let i = index - 1; i >= 0; i--) {
        const prev = outline[i];
        if (prev.kind === 'file') return item.id.startsWith(prev.id + '-') && collapsed.has(prev.id);
      }
      return false;
    }

    for (let i = index - 1; i >= 0; i--) {
      const prev = outline[i];
      if (prev.kind === 'file') {
        if ((item.id.startsWith(prev.id + '-') || item.fileName === prev.title) && collapsed.has(prev.id)) return true;
        break;
      }
    }

    let level = item.level;
    for (let i = index - 1; i >= 0; i--) {
      const prev = outline[i];
      if (prev.kind === 'file' || prev.fileName !== item.fileName) break;
      if (prev.level < level) {
        if (collapsed.has(prev.id)) return true;
        level = prev.level;
      }
    }
    return false;
  };

  const toggle = (id: string, e: React.MouseEvent) => {
    e.stopPropagation();
    setCollapsed((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  };

  const collapseAll = () =>
    setCollapsed(new Set(outline.filter((_, i) => hasChildren(i)).map((item) => item.id)));

  const caret = (id: string, show: boolean) =>
    show ? (
      <button
        type="button"
        onClick={(e) => toggle(id, e)}
        className="w-4 h-4 flex items-center justify-center rounded hover:bg-white/[0.1] text-zinc-400 shrink-0"
      >
        {collapsed.has(id) ? <ChevronRight size={11} /> : <ChevronDown size={11} />}
      </button>
    ) : (
      <span className="w-4 shrink-0" />
    );

  if (outline.length === 0) {
    return (
      <div className="px-3 py-8 text-center text-zinc-500 text-[11px] leading-relaxed">
        Chưa có chương, mục hay môi trường nào.
        <br />
        Dùng nút <span className="text-zinc-300">Chèn</span> trên thanh công cụ để thêm.
      </div>
    );
  }

  return (
    <div className="p-1.5">
      <div className="flex items-center justify-end gap-0.5 pb-1">
        <button onClick={collapseAll} title="Thu gọn tất cả" className="p-1 rounded text-zinc-500 hover:text-zinc-200 hover:bg-white/[0.06]">
          <ChevronsDownUp size={12} />
        </button>
        <button onClick={() => setCollapsed(new Set())} title="Mở rộng tất cả" className="p-1 rounded text-zinc-500 hover:text-zinc-200 hover:bg-white/[0.06]">
          <ChevronsUpDown size={12} />
        </button>
      </div>

      {outline.map((item, index) => {
        if (isHidden(index)) return null;
        const kids = hasChildren(index);

        if (item.kind === 'file') {
          const target = item.command?.match(/\{([^}]+)\}/)?.[1] ?? item.title;
          const fileName = target.endsWith('.tex') ? target : `${target}.tex`;
          return (
            <div key={item.id} className="mt-1.5 flex items-center gap-1 px-0.5 py-1 rounded-md bg-indigo-950/30 border border-indigo-500/20">
              {caret(item.id, kids)}
              <button
                onClick={() => onSelectFile(fileName)}
                title={`Mở ${fileName}`}
                className="flex-1 min-w-0 flex items-center gap-1.5 text-[11px] font-semibold text-zinc-100 hover:text-white"
              >
                <FileCode2 size={12} className="text-indigo-400 shrink-0" />
                <span className="truncate font-mono">{item.title}</span>
              </button>
              <button
                onClick={() => onNavigateToLine(item.line, rootFileName)}
                title={`Dòng ${item.line} trong ${rootFileName}`}
                className="font-mono text-[9.5px] text-indigo-300/70 hover:text-indigo-200 px-1 shrink-0"
              >
                :{item.line}
              </button>
            </div>
          );
        }

        const isNear = (!item.fileName || item.fileName === activeFileName) && Math.abs(item.line - currentLine) <= 2;
        return (
          <div
            key={item.id}
            className={`group flex items-center rounded ${
              isNear ? 'bg-indigo-500/20 text-indigo-100' : 'text-zinc-400 hover:bg-white/[0.04] hover:text-zinc-200'
            }`}
            style={{ paddingLeft: `${Math.max(2, (item.level - 1) * 8)}px` }}
          >
            {caret(item.id, kids)}
            <button
              onClick={() => onNavigateToLine(item.line, item.fileName)}
              title={`${item.title} (dòng ${item.line})`}
              className="flex-1 min-w-0 flex items-center gap-1.5 py-1 pr-1 text-left"
            >
              {KIND_ICON[item.kind]}
              <span
                className={`truncate text-[11px] ${
                  item.kind === 'chapter' || item.kind === 'part'
                    ? 'font-bold text-zinc-100'
                    : item.kind === 'section'
                      ? 'font-medium text-zinc-200'
                      : ''
                }`}
              >
                {item.title}
              </span>
            </button>
            <span className="font-mono text-[9.5px] text-zinc-600 group-hover:text-zinc-400 pr-1.5 shrink-0">:{item.line}</span>
          </div>
        );
      })}
    </div>
  );
};
