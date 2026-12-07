import React, { useState, useRef, useEffect, useMemo } from 'react';
import { FileText } from 'lucide-react';
import { PdfToolbar } from './PdfToolbar';
import { PdfPageCanvas } from './PdfPageCanvas';
import type { ActiveFocusBlock, CompilationScope, LatexDiagnostic, SyncPoint } from '../../../types';

interface PdfSyncViewportProps {
  pdfPath?: string;
  pdfBase64?: string;
  pageCount?: number;
  scope: CompilationScope;
  syncHighlight?: SyncPoint | null;
  onInverseSearch: (page: number, x: number, y: number) => void;
  overfullHighlight: boolean;
  diagnostics: LatexDiagnostic[];
  buildTimeMs: number;
  activeFocusBlock?: ActiveFocusBlock;
  activeFileName?: string;
}

export const PdfSyncViewport: React.FC<PdfSyncViewportProps> = ({
  pdfBase64,
  pageCount,
  scope,
  syncHighlight,
  onInverseSearch,
  overfullHighlight,
  diagnostics,
  buildTimeMs,
  activeFocusBlock,
  activeFileName,
}) => {
  const [zoom, setZoom] = useState<number>(1.0);
  const [currentPage, setCurrentPage] = useState<number>(1);
  const totalPages = Math.max(1, pageCount || 1);
  const safePage = Math.min(currentPage, totalPages);

  const viewportRef = useRef<HTMLDivElement>(null);
  const clickFlashTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const [viewMode, setViewMode] = useState<'pdf' | 'canvas'>('pdf');
  const [clickedCoord, setClickedCoord] = useState<{ x: number; y: number } | null>(null);

  useEffect(() => {
    return () => {
      if (clickFlashTimerRef.current) clearTimeout(clickFlashTimerRef.current);
    };
  }, []);

  const pdfUrl = useMemo(() => {
    if (!pdfBase64) return undefined;
    try {
      const byteCharacters = atob(pdfBase64);
      const byteNumbers = new Uint8Array(byteCharacters.length);
      for (let i = 0; i < byteCharacters.length; i++) {
        byteNumbers[i] = byteCharacters.charCodeAt(i);
      }
      const blob = new Blob([byteNumbers], { type: 'application/pdf' });
      return URL.createObjectURL(blob);
    } catch (e) {
      console.error('Failed to create PDF blob URL:', e);
      return undefined;
    }
  }, [pdfBase64]);

  useEffect(() => {
    return () => {
      if (pdfUrl) URL.revokeObjectURL(pdfUrl);
    };
  }, [pdfUrl]);

  useEffect(() => {
    if (syncHighlight && viewportRef.current) {
      const targetY = syncHighlight.y * zoom;
      viewportRef.current.scrollTo({
        top: Math.max(0, targetY - 120),
        behavior: 'smooth',
      });
    }
  }, [syncHighlight, zoom]);

  const handleCanvasClick = (e: React.MouseEvent<HTMLDivElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const clickX = (e.clientX - rect.left) / zoom;
    const clickY = (e.clientY - rect.top) / zoom;

    setClickedCoord({ x: clickX, y: clickY });
    onInverseSearch(safePage, clickX, clickY);

    if (clickFlashTimerRef.current) clearTimeout(clickFlashTimerRef.current);
    clickFlashTimerRef.current = setTimeout(() => {
      setClickedCoord(null);
    }, 1500);
  };

  const hasOverfullWarnings = diagnostics.some((d) => d.category === 'box_warning');

  return (
    <div className="relative w-full h-full bg-[#0D0D10] flex flex-col select-none overflow-hidden">
      <PdfToolbar
        viewMode={viewMode}
        onViewModeChange={setViewMode}
        scope={scope}
        buildTimeMs={buildTimeMs}
        currentPage={safePage}
        totalPages={totalPages}
        onPageChange={setCurrentPage}
        zoom={zoom}
        onZoomChange={setZoom}
      />

      <div
        ref={viewportRef}
        className="flex-1 w-full h-full overflow-auto bg-dot-grid p-4 flex justify-center items-start"
      >
        {viewMode === 'pdf' ? (
          pdfUrl ? (
            <div className="w-full h-full flex flex-col items-center">
              <iframe
                key={`${pdfUrl}#page=${safePage}`}
                src={`${pdfUrl}#page=${safePage}&toolbar=0&navpanes=0`}
                className="w-full h-full border border-white/[0.1] rounded bg-white shadow-2xl"
                title="Compiled LaTeX PDF"
              />
            </div>
          ) : (
            <div className="flex flex-col items-center justify-center h-full text-zinc-500 gap-3 my-auto">
              <FileText size={40} className="text-zinc-600 animate-pulse" />
              <div className="text-center">
                <p className="text-sm font-medium text-zinc-300">Chưa có bản build PDF</p>
                <p className="text-xs text-zinc-500 mt-1">
                  Nhấn <kbd className="px-1.5 py-0.5 rounded bg-zinc-800 text-indigo-400 border border-zinc-700 font-mono">Ctrl + Enter</kbd> hoặc nút <span className="text-indigo-400 font-semibold">Biên dịch</span> để tạo PDF
                </p>
              </div>
            </div>
          )
        ) : (
          <PdfPageCanvas
            zoom={zoom}
            scope={scope}
            buildTimeMs={buildTimeMs}
            activeFocusBlock={activeFocusBlock}
            activeFileName={activeFileName}
            overfullHighlight={overfullHighlight}
            hasOverfullWarnings={hasOverfullWarnings}
            syncHighlight={syncHighlight}
            clickedCoord={clickedCoord}
            onCanvasClick={handleCanvasClick}
            onSwitchToPdf={() => setViewMode('pdf')}
          />
        )}
      </div>
    </div>
  );
};
