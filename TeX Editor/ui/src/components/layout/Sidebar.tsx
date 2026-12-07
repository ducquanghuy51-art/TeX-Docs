import React, { useState } from 'react';
import { ListTree, FolderKanban } from 'lucide-react';

type SidebarTab = 'project' | 'outline';

interface SidebarProps {
  isOpen: boolean;
  /** Session card, always at the very top. */
  header: React.ReactNode;
  projectTab: React.ReactNode;
  outlineTab: React.ReactNode;
  outlineCount: number;
}

const TABS: { id: SidebarTab; label: string; Icon: typeof ListTree }[] = [
  { id: 'project', label: 'Dự án', Icon: FolderKanban },
  { id: 'outline', label: 'Mục lục', Icon: ListTree },
];

/** Left panel: session card + two tabs (project files / document outline). */
export const Sidebar: React.FC<SidebarProps> = ({ isOpen, header, projectTab, outlineTab, outlineCount }) => {
  const [tab, setTab] = useState<SidebarTab>('project');
  if (!isOpen) return null;

  return (
    <aside className="w-[260px] min-w-[260px] h-full bg-surface-toolbar border-r border-white/[0.08] flex flex-col select-none text-xs z-30">
      {header}
      <div className="px-2 py-1.5 border-b border-white/[0.06] bg-[#0D0D10] shrink-0">
        <div className="grid grid-cols-2 gap-0.5 p-0.5 bg-black/40 rounded-lg border border-white/[0.04]">
          {TABS.map(({ id, label, Icon }) => (
            <button
              key={id}
              onClick={() => setTab(id)}
              className={`flex items-center justify-center gap-1.5 py-1 rounded-md text-[11px] font-medium ${
                tab === id ? 'bg-white/[0.1] text-white font-semibold' : 'text-zinc-400 hover:text-zinc-200 hover:bg-white/[0.04]'
              }`}
            >
              <Icon size={12} className={tab === id ? 'text-indigo-400' : 'text-zinc-500'} />
              {label}
              {id === 'outline' && outlineCount > 0 && <span className="text-[9.5px] font-mono text-zinc-500">{outlineCount}</span>}
            </button>
          ))}
        </div>
      </div>
      <div className="flex-1 overflow-y-auto overflow-x-hidden">{tab === 'project' ? projectTab : outlineTab}</div>
    </aside>
  );
};
