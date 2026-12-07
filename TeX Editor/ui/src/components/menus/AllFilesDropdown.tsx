import React, { useMemo, useState } from 'react';
import { ChevronDown, FileCode2, Search, X } from 'lucide-react';
import { DropdownMenu } from '../ui/DropdownMenu';

interface AllFilesDropdownProps {
  files: Record<string, string>;
  rootFileName: string;
  openTabs: string[];
  activeFileName: string;
  onSelectFile: (fileName: string) => void;
  onCloseTab: (fileName: string) => void;
  onCloseOtherTabs: (fileName: string) => void;
}

const FileList: React.FC<AllFilesDropdownProps & { close: () => void }> = ({
  files,
  rootFileName,
  openTabs,
  activeFileName,
  onSelectFile,
  onCloseTab,
  onCloseOtherTabs,
  close,
}) => {
  const [search, setSearch] = useState('');
  const list = useMemo(() => {
    const q = search.toLowerCase().trim();
    return Object.keys(files)
      .filter((f) => !q || f.toLowerCase().includes(q))
      .sort((a, b) => (a === rootFileName ? -1 : b === rootFileName ? 1 : a.localeCompare(b)));
  }, [files, search, rootFileName]);

  return (
    <>
      <div className="px-2 pb-1.5 pt-0.5 border-b border-white/[0.06] space-y-1">
        <div className="relative">
          <Search size={11} className="absolute left-2 top-1.5 text-zinc-500" />
          <input
            autoFocus
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Tìm tệp…"
            className="w-full pl-6 pr-2 py-1 rounded bg-black/40 border border-white/[0.08] text-[11px] font-mono text-zinc-200 placeholder:text-zinc-600 focus:outline-none focus:border-indigo-500"
          />
        </div>
        {openTabs.length > 2 && (
          <button
            onClick={() => {
              onCloseOtherTabs(activeFileName);
              close();
            }}
            className="text-[10px] text-zinc-500 hover:text-indigo-300"
          >
            Đóng các tab khác
          </button>
        )}
      </div>
      <div className="max-h-72 overflow-y-auto py-1">
        {list.length === 0 && <div className="px-3 py-2 text-center text-zinc-500 italic">Không có tệp phù hợp</div>}
        {list.map((f) => {
          const isRoot = f === rootFileName;
          const isOpen = openTabs.includes(f);
          return (
            <div
              key={f}
              onClick={() => {
                onSelectFile(f);
                close();
              }}
              className={`group px-3 py-1 flex items-center gap-2 cursor-pointer hover:bg-white/[0.06] ${
                f === activeFileName ? 'text-indigo-300' : 'text-zinc-300'
              }`}
            >
              <FileCode2 size={12} className={isRoot ? 'text-indigo-400 shrink-0' : 'text-zinc-500 shrink-0'} />
              <span className="font-mono text-[11px] truncate flex-1">{f}</span>
              {isRoot && <span className="text-[9px] px-1 rounded bg-indigo-500/20 text-indigo-300 font-bold uppercase">gốc</span>}
              {!isRoot && isOpen && (
                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    onCloseTab(f);
                  }}
                  title="Đóng tab"
                  className="opacity-0 group-hover:opacity-100 p-0.5 rounded hover:bg-white/[0.1] text-zinc-500 hover:text-zinc-200"
                >
                  <X size={11} />
                </button>
              )}
            </div>
          );
        })}
      </div>
    </>
  );
};

/** Editor tab bar: jump to any project file, close tabs. */
export const AllFilesDropdown: React.FC<AllFilesDropdownProps> = (props) => (
  <DropdownMenu
    align="right"
    widthClass="w-64"
    trigger={({ open, toggle }) => (
      <button
        onClick={toggle}
        title="Tất cả tệp trong dự án"
        className={`flex items-center gap-1 px-1.5 h-[22px] rounded text-[10.5px] font-mono text-zinc-400 hover:text-zinc-100 hover:bg-white/[0.08] ${
          open ? 'bg-white/[0.08] text-zinc-100' : ''
        }`}
      >
        {Object.keys(props.files).length} tệp
        <ChevronDown size={11} className={`transition-transform ${open ? 'rotate-180' : ''}`} />
      </button>
    )}
  >
    {(close) => <FileList {...props} close={close} />}
  </DropdownMenu>
);
