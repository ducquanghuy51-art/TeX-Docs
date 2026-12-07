import React from 'react';
import { Search } from 'lucide-react';
import type { BuiltinPackageItem } from '../../../types';

interface PackageGroup {
  title: string;
  items: BuiltinPackageItem[];
}

interface PackageSidebarProps {
  listQuery: string;
  onListQueryChange: (q: string) => void;
  creating: boolean;
  newName: string;
  listed: PackageGroup[];
  selected: string | null;
  activePackages: string[];
  rootFileName: string;
  onSelect: (fileName: string) => void;
}

export const PackageSidebar: React.FC<PackageSidebarProps> = ({
  listQuery,
  onListQueryChange,
  creating,
  newName,
  listed,
  selected,
  activePackages,
  rootFileName,
  onSelect,
}) => (
  <aside className="w-[280px] shrink-0 flex flex-col border-r border-white/[0.08] bg-surface-panel">
    <div className="p-2 border-b border-white/[0.06]">
      <div className="relative">
        <Search size={12} className="absolute left-2.5 top-2 text-zinc-500" />
        <input
          value={listQuery}
          onChange={(e) => onListQueryChange(e.target.value)}
          placeholder="Tìm gói…"
          className="w-full h-7 pl-7 pr-2 rounded-md bg-black/40 border border-white/[0.1] placeholder:text-zinc-600 focus:outline-none focus:border-indigo-500/60"
        />
      </div>
    </div>
    <div className="flex-1 overflow-y-auto p-2 space-y-3">
      {creating && (
        <div className="px-2 py-1.5 rounded-md bg-indigo-500/15 text-indigo-200 font-mono">{newName.trim() || 'gói mới'}.sty</div>
      )}
      {listed.map((g) => (
        <div key={g.title}>
          <div className="px-1.5 pb-1 text-[9.5px] uppercase tracking-wider font-semibold text-zinc-500">
            {g.title} <span className="text-zinc-600 font-mono normal-case">({g.items.length})</span>
          </div>
          {g.items.map((p) => (
            <button
              key={p.fileName}
              onClick={() => onSelect(p.fileName)}
              title={p.path}
              className={`w-full flex items-start gap-2 px-2 py-1.5 rounded-md text-left ${
                p.fileName === selected && !creating ? 'bg-white/[0.08]' : 'hover:bg-white/[0.04]'
              }`}
            >
              <span
                className={`mt-1 w-1.5 h-1.5 rounded-full shrink-0 ${activePackages.includes(p.name) ? 'bg-emerald-400' : 'bg-transparent'}`}
                title={activePackages.includes(p.name) ? `Đang dùng trong ${rootFileName}` : undefined}
              />
              <span className="min-w-0">
                <span className="block font-mono text-[11.5px] text-zinc-100 truncate">{p.fileName}</span>
                <span className="block text-[10.5px] text-zinc-500 truncate">{p.description}</span>
              </span>
            </button>
          ))}
        </div>
      ))}
    </div>
    <div className="px-3 py-2 border-t border-white/[0.06] text-[10px] text-zinc-500 flex items-center gap-1.5">
      <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" /> Đang dùng trong {rootFileName}
    </div>
  </aside>
);
