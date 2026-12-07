import type { TeXEngine } from '../types';

/** Engines offered in the UI (latexmk is not wired in the backend). */
export const ENGINES: { id: TeXEngine; label: string; desc: string }[] = [
  { id: 'pdflatex', label: 'pdfLaTeX', desc: 'Nhanh nhất, phông Type 1' },
  { id: 'xelatex', label: 'XeLaTeX', desc: 'Unicode, phông hệ thống (OTF/TTF)' },
  { id: 'lualatex', label: 'LuaLaTeX', desc: 'Unicode, Lua, OpenType' },
];

export const engineLabel = (id: TeXEngine | string) => ENGINES.find((e) => e.id === id)?.label ?? id;
