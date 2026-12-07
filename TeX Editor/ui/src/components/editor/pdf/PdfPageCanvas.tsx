import React from 'react';
import { AlertTriangle, MousePointerClick } from 'lucide-react';
import type { ActiveFocusBlock, CompilationScope, SyncPoint } from '../../../types';

interface PdfPageCanvasProps {
  zoom: number;
  scope: CompilationScope;
  buildTimeMs: number;
  activeFocusBlock?: ActiveFocusBlock;
  activeFileName?: string;
  overfullHighlight: boolean;
  hasOverfullWarnings: boolean;
  syncHighlight?: SyncPoint | null;
  clickedCoord: { x: number; y: number } | null;
  onCanvasClick: (e: React.MouseEvent<HTMLDivElement>) => void;
  onSwitchToPdf: () => void;
}

export const PdfPageCanvas: React.FC<PdfPageCanvasProps> = ({
  zoom,
  scope,
  buildTimeMs,
  activeFocusBlock,
  activeFileName,
  overfullHighlight,
  hasOverfullWarnings,
  syncHighlight,
  clickedCoord,
  onCanvasClick,
  onSwitchToPdf,
}) => (
  <div
    onClick={onCanvasClick}
    style={{ transform: `scale(${zoom})`, transformOrigin: 'top center' }}
    className="relative w-[595px] min-h-[842px] bg-white text-zinc-900 rounded-sm shadow-2xl p-12 transition-transform duration-100 ease-out cursor-crosshair group"
  >
    <div className="absolute right-3 top-3 opacity-0 group-hover:opacity-100 transition-opacity bg-zinc-900/80 backdrop-blur-sm text-zinc-200 px-2 py-1 rounded text-[10px] font-sans flex items-center gap-1 pointer-events-none shadow-md">
      <MousePointerClick size={11} className="text-indigo-400" />
      <span>Click anywhere for SyncTeX Inverse Search</span>
    </div>

    {scope === 'focus' ? (
      <div className="space-y-4 pt-2">
        <div className="border-b-2 border-indigo-500 pb-2 flex items-center justify-between">
          <div className="flex items-center gap-1.5">
            <span className="text-xs font-mono font-bold tracking-wider uppercase text-indigo-600">
              ⚡ FastTeX Focus Block
            </span>
            {activeFocusBlock?.label && (
              <span className="text-[10px] font-mono px-1.5 py-0.2 rounded bg-indigo-100 text-indigo-700 font-bold">
                {activeFocusBlock.label}
              </span>
            )}
          </div>
          <span className="text-[10px] font-mono text-zinc-500">{buildTimeMs}ms (.fmt cache)</span>
        </div>

        <div className="p-3 bg-indigo-50/80 border border-indigo-200 rounded-lg flex items-center justify-between">
          <div className="text-xs text-indigo-900">
            <span className="font-semibold">Bản xem trước mô phỏng toạ độ.</span>
            <div className="text-[11px] text-indigo-700">
              Đang cô lập tại file <span className="font-mono font-semibold">{activeFileName}</span> (dòng {activeFocusBlock?.startLine || 1} - {activeFocusBlock?.endLine || 1}).
            </div>
          </div>
          <button
            onClick={onSwitchToPdf}
            className="px-2.5 py-1 rounded bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-medium transition-colors shadow-sm shrink-0 ml-2"
          >
            Xem PDF thật
          </button>
        </div>

        <div className="p-4 bg-zinc-50 border border-zinc-200 rounded-md">
          <div className="text-[11px] font-mono text-zinc-500 uppercase tracking-wide mb-2 flex items-center justify-between">
            <span>Nội dung khối ({activeFocusBlock?.kind || 'block'})</span>
            <span>{activeFocusBlock ? `${activeFocusBlock.endLine - activeFocusBlock.startLine + 1} dòng` : ''}</span>
          </div>

          <pre className="font-mono text-xs bg-white p-3 rounded border border-zinc-200 text-zinc-800 overflow-x-auto whitespace-pre-wrap leading-relaxed shadow-inner">
            {activeFocusBlock?.content || '% Đặt con trỏ vào một khối công thức hoặc hình vẽ để cô lập...'}
          </pre>
        </div>
      </div>
    ) : (
      <div className="space-y-6 font-serif text-zinc-900 leading-relaxed text-[13px]">
        <div className="text-center space-y-1 mb-8">
          <h1 className="text-2xl font-bold font-serif text-zinc-900">FastTeX Architecture Verification</h1>
          <p className="text-xs text-zinc-600 italic">Systems Engineering Team</p>
          <p className="text-[10px] font-mono text-zinc-500">October 25, 2026</p>
        </div>

        <div>
          <h2 className="text-base font-bold text-zinc-900 mb-2 border-b border-zinc-300 pb-1">1. Introduction</h2>
          <p className="text-justify indent-6">
            This document demonstrates the ultra-fast local TeX Live wrapper with automatic format
            dumping (<code className="font-mono text-xs bg-zinc-100 px-1">.fmt</code> caching) and
            workspace shadowing. Heavy packages including TikZ, tcolorbox, and complex math fonts
            load in under 15ms directly from memory.
          </p>
        </div>

        <div className="relative py-2 my-2 text-center text-base">
          <div className="inline-block px-4 py-1.5">
            <span className="text-lg">{'$$e^{i\\pi} + 1 = 0$$'}</span>
          </div>
          <span className="absolute right-2 top-3 text-xs font-mono text-zinc-500">(1)</span>
        </div>

        <div>
          <h2 className="text-base font-bold text-zinc-900 mb-2 border-b border-zinc-300 pb-1">
            2. Interactive TikZ Graphic
          </h2>
          <div className="flex justify-center my-4">
            <div className="w-56 h-28 rounded border-2 border-indigo-600 bg-indigo-50 flex items-center justify-center shadow-sm">
              <span className="font-serif text-indigo-950 font-bold">FastTeX Studio Focus</span>
            </div>
          </div>
        </div>

        <div className="relative">
          <p className="text-justify indent-6">
            {'The Cauchy Integral Formula asserts that for any holomorphic function $f(z)$ within a closed contour $\\gamma$:'}
            <br />
            <span className="block text-center my-2 text-base">
              {'$$f(a) = \\frac{1}{2\\pi i} \\oint_\\gamma \\frac{f(z)}{z - a} dz$$'}
            </span>
          </p>

          {overfullHighlight && hasOverfullWarnings && (
            <div className="absolute -right-8 top-1 flex items-center gap-1 bg-amber-500 text-zinc-950 text-[10px] font-mono px-1.5 py-0.5 rounded shadow-lg animate-pulse">
              <AlertTriangle size={11} />
              <span>Overfull \hbox (+12.4pt)</span>
            </div>
          )}
        </div>

        <div className="p-4 rounded border-l-4 border-indigo-600 bg-indigo-50/60 shadow-sm space-y-1">
          <div className="text-xs font-bold text-indigo-900">Note on Compilation Speed</div>
          <p className="text-xs text-indigo-950 leading-normal">
            Precompiled <code className="font-mono text-[11px]">.fmt</code> memory dumps bypass LaTeX
            package re-parsing entirely. Live focus previews build incrementally in ~35ms.
          </p>
        </div>
      </div>
    )}

    {syncHighlight && (
      <div
        style={{
          left: `${syncHighlight.x}px`,
          top: `${syncHighlight.y}px`,
          width: `${syncHighlight.width}px`,
          height: `${syncHighlight.height}px`,
        }}
        className="absolute pointer-events-none rounded border-2 border-indigo-500 bg-indigo-500/20 shadow-glow-indigo synctex-highlight transition-all duration-300"
      />
    )}

    {clickedCoord && (
      <div
        style={{
          left: `${clickedCoord.x - 12}px`,
          top: `${clickedCoord.y - 12}px`,
        }}
        className="absolute w-6 h-6 rounded-full border-2 border-indigo-500 bg-indigo-500/40 animate-ping pointer-events-none"
      />
    )}
  </div>
);
