import { DOCUMENT_CATEGORIES } from '../../../data/themes';
import { demoForStyle } from '../../../data/demoProjects';
import type { StarterKind } from '../../../services/projectStarter';

export type WorkspaceTab = 'current' | 'create' | 'open' | 'demos' | 'external';
export type WorkspaceSection = WorkspaceTab | 'recent';

export interface TemplateChoice {
  id: string;
  label: string;
  files?: Record<string, string>;
  engine?: string;
}

export const BLANK_TEMPLATE: TemplateChoice = { id: 'blank', label: 'Không dùng mẫu' };

export const TEMPLATE_GROUPS = DOCUMENT_CATEGORIES.map((cat) => ({
  name: cat.name,
  items: cat.styles.map<TemplateChoice>((st) => ({
    id: st.id,
    label: st.name,
    files: { 'main.tex': st.sampleTemplate },
    engine: st.requiredEngine,
  })),
}));

export const TEMPLATES: TemplateChoice[] = [BLANK_TEMPLATE, ...TEMPLATE_GROUPS.flatMap((g) => g.items)];

export const DEMO_GROUPS = DOCUMENT_CATEGORIES.map((cat) => ({
  name: cat.name,
  items: cat.styles.flatMap((style) => {
    const demo = demoForStyle(style.id);
    return demo ? [{ style, demo }] : [];
  }),
})).filter((g) => g.items.length > 0);

export const KIND_HINT: Record<StarterKind, string> = {
  article: 'Chia theo mục, không có chương',
  report: 'Có chương và mục lục',
  book: 'Có chương, mục lục, in hai mặt',
};

export const BTN =
  'flex items-center gap-1.5 px-3 py-1.5 rounded-md bg-white/[0.06] hover:bg-white/[0.1] border border-white/[0.08] text-zinc-200 transition-colors disabled:opacity-40';
export const BTN_PRIMARY =
  'flex items-center gap-1.5 px-3.5 py-2 rounded-md bg-indigo-600 hover:bg-indigo-500 text-white font-semibold transition-colors disabled:opacity-40';
export const INPUT =
  'w-full h-8 bg-black/40 border border-white/[0.1] rounded-md px-2.5 text-xs text-zinc-100 placeholder:text-zinc-600 focus:outline-none focus:border-indigo-500/60';

export const fmtSize = (n: number) =>
  n < 1024 ? `${n} B` : n < 1048576 ? `${(n / 1024).toFixed(1)} KB` : `${(n / 1048576).toFixed(1)} MB`;

export const fmtDate = (ms: number) =>
  new Date(ms).toLocaleString('vi-VN', { day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' });

export const baseName = (p: string) => p.split(/[\\/]/).pop() ?? p;
export const stem = (p: string) => baseName(p).replace(/\.[^.]+$/, '');
export const fold = (s: string) =>
  s
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/đ/gi, 'd')
    .toLowerCase();
