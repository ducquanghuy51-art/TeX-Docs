import React, { useMemo } from 'react';
import { Boxes, ChevronRight, FileText, Image as ImageIcon, Package, Palette } from 'lucide-react';
import { Collapsible } from '../ui/Collapsible';
import { DOCUMENT_CATEGORIES } from '../../data/themes';
import { detectStyle } from '../../data/styleLine';
import type { PackageInfo, ProjectFileEntry } from '../../types';

interface ProjectTabProps {
  /** The project file manager (only in project mode). */
  filesPanel?: React.ReactNode;
  files: Record<string, string>;
  assets: ProjectFileEntry[];
  rootFileName: string;
  packages: PackageInfo[];
  onSelectFile: (fileName: string) => void;
  onNavigateToLine: (line: number, fileName?: string) => void;
  onOpenStyles: () => void;
  onOpenLibrary: () => void;
}

const formatSize = (bytes: number) =>
  bytes < 1024 ? `${bytes} B` : bytes < 1024 * 1024 ? `${(bytes / 1024).toFixed(0)} KB` : `${(bytes / 1048576).toFixed(1)} MB`;

const ROW = 'w-full flex items-center gap-1.5 px-1.5 py-1 rounded-md text-left hover:bg-white/[0.04]';

/** Sidebar "Dự án" tab: files, resources, style and packages of the open project. */
export const ProjectTab: React.FC<ProjectTabProps> = ({
  filesPanel,
  files,
  assets,
  rootFileName,
  packages,
  onSelectFile,
  onNavigateToLine,
  onOpenStyles,
  onOpenLibrary,
}) => {
  const style = useMemo(() => detectStyle(files[rootFileName] ?? ''), [files, rootFileName]);
  const category = style ? DOCUMENT_CATEGORIES.find((c) => c.id === style.categoryId) : undefined;

  const resources = useMemo(() => {
    const text = Object.keys(files)
      .filter((f) => !f.endsWith('.tex'))
      .map((path) => ({ path, isBinary: false, size: files[path].length }));
    return [...text, ...assets].sort((a, b) => a.path.localeCompare(b.path));
  }, [files, assets]);

  return (
    <div>
      {filesPanel}

      {resources.length > 0 && (
        <Collapsible title="Tài nguyên" count={resources.length} defaultOpen={resources.length <= 8}>
          {resources.map((r) => (
            <button
              key={r.path}
              onClick={() => !r.isBinary && onSelectFile(r.path)}
              disabled={r.isBinary}
              title={r.isBinary ? `${r.path} (${formatSize(r.size)})` : `${r.path}\nBấm để mở`}
              className={`${ROW} disabled:hover:bg-transparent disabled:cursor-default`}
            >
              {r.isBinary ? (
                <ImageIcon size={12} className="text-emerald-400 shrink-0" />
              ) : (
                <FileText size={12} className="text-zinc-400 shrink-0" />
              )}
              <span className="font-mono text-[11px] text-zinc-300 truncate flex-1">{r.path}</span>
              {r.isBinary && <span className="text-[9.5px] font-mono text-zinc-600 shrink-0">{formatSize(r.size)}</span>}
            </button>
          ))}
        </Collapsible>
      )}

      <Collapsible title="Phong cách">
        <button onClick={onOpenStyles} className={`${ROW} group`} title="Chọn hoặc đổi phong cách tài liệu">
          <Palette size={12} className="text-pink-400 shrink-0" />
          <span className="flex-1 min-w-0">
            <span className="block text-[11px] font-semibold text-zinc-100 truncate">{style ? style.name : 'Chưa chọn phong cách'}</span>
            <span className="block text-[10px] text-zinc-500 truncate">{category ? category.name : 'LaTeX tiêu chuẩn'}</span>
          </span>
          {style && (
            <span className="flex gap-0.5 shrink-0">
              <span className="w-2 h-2 rounded-full" style={{ backgroundColor: style.primaryColor }} />
              <span className="w-2 h-2 rounded-full" style={{ backgroundColor: style.accentColor }} />
            </span>
          )}
          <span className="text-[10px] text-indigo-300 shrink-0 flex items-center">
            {style ? 'Đổi' : 'Chọn'}
            <ChevronRight size={10} />
          </span>
        </button>
      </Collapsible>

      <Collapsible
        title="Gói đang dùng"
        count={packages.length}
        defaultOpen={false}
        actions={
          <button
            onClick={onOpenLibrary}
            title="Mở Gói TeX (Ctrl+L)"
            className="flex items-center gap-1 px-1.5 py-0.5 rounded text-[10px] text-indigo-300 hover:bg-indigo-500/15"
          >
            <Boxes size={11} /> Quản lý
          </button>
        }
      >
        {packages.length === 0 ? (
          <div className="px-1.5 py-1 text-[10.5px] text-zinc-500">Tệp gốc chưa nạp gói nào.</div>
        ) : (
          <div className="flex flex-wrap gap-1 px-1">
            {packages.map((pkg) => (
              <button
                key={`${pkg.name}-${pkg.line}`}
                onClick={() => onNavigateToLine(pkg.line, rootFileName)}
                title={`\\usepackage{${pkg.name}} — dòng ${pkg.line}`}
                className={`flex items-center gap-1 px-1.5 py-0.5 rounded font-mono text-[10px] border ${
                  pkg.isCustom
                    ? 'bg-indigo-500/10 border-indigo-500/25 text-indigo-200'
                    : 'bg-white/[0.03] border-white/[0.06] text-zinc-300'
                } hover:border-white/[0.2]`}
              >
                <Package size={9} className="shrink-0 opacity-60" />
                {pkg.name}
              </button>
            ))}
          </div>
        )}
      </Collapsible>
    </div>
  );
};
