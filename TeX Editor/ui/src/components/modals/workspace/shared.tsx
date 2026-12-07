import React from 'react';
import { BookOpen, Briefcase, FileText, Sparkles } from 'lucide-react';
import { engineLabel } from '../../../data/engines';
import type { DemoProject } from '../../../data/demoProjects';
import type { StarterKind } from '../../../services/projectStarter';
import { BTN } from './utils';

export const KindIcon: React.FC<{ kind: StarterKind }> = ({ kind }) => {
  if (kind === 'article') return <FileText size={16} />;
  if (kind === 'report') return <Briefcase size={16} />;
  return <BookOpen size={16} />;
};

export const NavItem: React.FC<{
  active: boolean;
  icon: React.ReactNode;
  label: string;
  hint?: string;
  onClick: () => void;
}> = ({ active, icon, label, hint, onClick }) => (
  <button
    onClick={onClick}
    className={`w-full flex items-center gap-2.5 px-2.5 py-2 rounded-md text-left transition-colors ${
      active ? 'bg-indigo-500/15 text-indigo-100' : 'text-zinc-300 hover:bg-white/[0.04]'
    }`}
  >
    <span className={active ? 'text-indigo-300' : 'text-zinc-500'}>{icon}</span>
    <span className="min-w-0 flex-1">
      <span className="block text-[12px] font-medium truncate">{label}</span>
      {hint && <span className="block text-[10.5px] text-zinc-500 truncate">{hint}</span>}
    </span>
  </button>
);

export const ActionRow: React.FC<{
  icon: React.ReactNode;
  label: string;
  hint: string;
  disabled: boolean;
  onClick: () => void;
}> = ({ icon, label, hint, disabled, onClick }) => (
  <button
    onClick={onClick}
    disabled={disabled}
    className="w-full flex items-center gap-3 px-4 py-3 rounded-lg border border-white/[0.08] bg-white/[0.02] hover:bg-white/[0.05] hover:border-indigo-500/40 text-left transition-colors disabled:opacity-40"
  >
    <span className="text-indigo-300">{icon}</span>
    <span className="min-w-0">
      <span className="block text-[13px] font-semibold text-zinc-100">{label}</span>
      <span className="block text-[11px] text-zinc-500">{hint}</span>
    </span>
  </button>
);

export const DemoCard: React.FC<{
  demo: DemoProject;
  title: string;
  swatches?: string[];
  mono?: boolean;
  disabled: boolean;
  onCreate: (demo: DemoProject) => void;
}> = ({ demo, title, swatches, mono, disabled, onCreate }) => (
  <div className="flex flex-col gap-2 p-3 rounded-lg border border-white/[0.08] bg-white/[0.02]">
    <div className="flex items-center gap-2 min-w-0">
      {swatches && (
        <span className="flex gap-0.5 shrink-0">
          {swatches.map((c) => (
            <span key={c} className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: c }} />
          ))}
        </span>
      )}
      <span className={`text-[12.5px] font-semibold text-zinc-100 truncate ${mono ? 'font-mono' : ''}`}>{title}</span>
    </div>
    <p className="text-[11px] text-zinc-400 leading-snug flex-1">{demo.summary}</p>
    <div className="flex items-center gap-1.5">
      <span className="text-[10px] px-1.5 py-0.5 rounded bg-white/[0.06] text-zinc-400">
        {demo.pages[0]}–{demo.pages[1]} trang
      </span>
      <span className="text-[10px] px-1.5 py-0.5 rounded bg-white/[0.06] text-zinc-400">{engineLabel(demo.engine)}</span>
      <div className="flex-1" />
      <button className={BTN} onClick={() => onCreate(demo)} disabled={disabled}>
        <Sparkles size={12} /> Tạo và mở
      </button>
    </div>
  </div>
);

export const SectionTitle: React.FC<{ title: string; sub?: string }> = ({ title, sub }) => (
  <div className="space-y-1">
    <h2 className="text-lg font-semibold text-zinc-50">{title}</h2>
    {sub && <p className="text-[12px] text-zinc-500">{sub}</p>}
  </div>
);
