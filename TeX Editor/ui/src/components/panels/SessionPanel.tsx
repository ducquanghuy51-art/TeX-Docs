import React from 'react';
import { ChevronRight, Database, FileText, FolderOpen, FolderTree, Plus } from 'lucide-react';
import { FEATURES } from '../../config/features';
import type { SessionMode } from '../../types';

interface SessionPanelProps {
  mode?: SessionMode;
  name?: string;
  location?: string;
  /** Clicking a mode: open the workspace dialog for that mode (or the current session when already active). */
  onSwitchMode: (mode: SessionMode) => void;
  onOpenSession: () => void;
  onCreateProject: () => void;
  onOpenProject: () => void;
}

const MODES = [
  {
    id: 'external' as const,
    label: 'Tệp ngoài',
    Icon: FileText,
    active: 'bg-amber-500/20 text-amber-200 ring-1 ring-amber-400/50',
    hint: 'Mở tệp .tex trên ổ đĩa như TeXstudio',
  },
  {
    id: 'project' as const,
    label: 'Dự án',
    Icon: Database,
    active: 'bg-sky-500/20 text-sky-200 ring-1 ring-sky-400/50',
    hint: 'Mở / tạo tệp .ftproj — mọi tệp lưu trong CSDL dự án',
  },
];

/** Sidebar header: working mode and the open file / project. */
export const SessionPanel: React.FC<SessionPanelProps> = ({
  mode,
  name,
  location,
  onSwitchMode,
  onOpenSession,
  onCreateProject,
  onOpenProject,
}) => {
  const isProject = mode === 'project';
  const showSession = !!mode && (FEATURES.externalMode || isProject);

  return (
    <div className="p-2 border-b border-white/[0.06] bg-[#0D0D10] shrink-0 space-y-1.5">
      {FEATURES.externalMode && (
        <div className="text-[9px] uppercase tracking-wider font-semibold text-zinc-500 px-0.5">Chế độ làm việc</div>
      )}

      {FEATURES.externalMode && (
        <div className="grid grid-cols-2 gap-0.5 p-0.5 bg-black/40 rounded-lg border border-white/[0.04]">
          {MODES.map(({ id, label, Icon, active, hint }) => {
            const isActive = mode === id;
            return (
              <button
                key={id}
                onClick={() => onSwitchMode(id)}
                title={isActive ? `Đang ở chế độ ${label}` : `Chuyển sang chế độ ${label}: ${hint}`}
                className={`flex items-center justify-center gap-1.5 py-1.5 rounded-md text-[11px] font-semibold transition-colors ${
                  isActive ? active : 'text-zinc-500 hover:text-zinc-200 hover:bg-white/[0.05]'
                }`}
              >
                <Icon size={12} />
                {label}
              </button>
            );
          })}
        </div>
      )}

      {showSession ? (
        <button
          onClick={onOpenSession}
          title={`${location ?? ''}\nBấm để xem / quản lý tệp của phiên này`}
          className={`w-full flex items-center gap-2 px-2 py-1.5 rounded-lg border text-left transition-colors ${
            isProject
              ? 'bg-sky-950/30 border-sky-500/25 hover:border-sky-400/50'
              : 'bg-amber-950/20 border-amber-500/20 hover:border-amber-400/50'
          }`}
        >
          {isProject ? (
            <Database size={14} className="text-sky-400 shrink-0" />
          ) : (
            <FolderTree size={14} className="text-amber-400 shrink-0" />
          )}
          <div className="min-w-0 flex-1">
            <div className="text-[11.5px] font-semibold text-zinc-100 truncate">{name}</div>
            <div className="text-[9.5px] font-mono text-zinc-500 truncate text-left" dir="rtl">
              <bdi dir="ltr">{location}</bdi>
            </div>
          </div>
          <ChevronRight size={12} className="text-zinc-500 shrink-0" />
        </button>
      ) : (
        <div className="p-2 rounded-lg border border-dashed border-white/[0.12] space-y-1.5">
          <div className="text-[11px] text-zinc-300 font-medium">Chưa mở dự án</div>
          <div className="text-[10px] text-zinc-500 leading-snug">
            Tạo dự án trước; chương, hình ảnh và phong cách thêm sau.
          </div>
          <div className="grid grid-cols-2 gap-1">
            <button
              onClick={onCreateProject}
              className="flex items-center justify-center gap-1 py-1.5 rounded-md bg-indigo-600 hover:bg-indigo-500 text-white text-[11px] font-semibold"
            >
              <Plus size={12} /> Tạo dự án
            </button>
            <button
              onClick={onOpenProject}
              className="flex items-center justify-center gap-1 py-1.5 rounded-md bg-[#1D1D24] hover:bg-[#252530] border border-white/[0.08] text-[11px] text-zinc-200"
            >
              <FolderOpen size={12} /> Mở dự án
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
