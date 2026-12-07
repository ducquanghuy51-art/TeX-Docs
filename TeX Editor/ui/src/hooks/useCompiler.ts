import { useCallback, useEffect, useRef, useState } from 'react';
import { IpcService } from '../services/ipc';
import { notify } from '../services/feedback';
import type { CompilationScope, LatexDiagnostic, SyncPoint, TelemetryData, TeXEngine } from '../types';

interface UseCompilerOptions {
  files: Record<string, string>;
  activeFileName: string;
  rootFileName: string;
  cursorLine: number;
  sessionDir?: string;
  onNavigateToLine: (line: number, file?: string) => void;
}

export function useCompiler({
  files,
  activeFileName,
  rootFileName,
  cursorLine,
  sessionDir,
  onNavigateToLine,
}: UseCompilerOptions) {
  const [engine, setEngine] = useState<TeXEngine>('pdflatex');
  const [scope, setScope] = useState<CompilationScope>('full');
  const [isCompiling, setIsCompiling] = useState<boolean>(false);
  const [pdfBase64, setPdfBase64] = useState<string | undefined>(undefined);
  const [livePreview] = useState<boolean>(true);
  const [syncHighlight, setSyncHighlight] = useState<SyncPoint | null>(null);
  const [diagnostics, setDiagnostics] = useState<LatexDiagnostic[]>([]);
  const [telemetry, setTelemetry] = useState<TelemetryData>({
    engine: 'pdflatex',
    fmtHit: false,
    passes: 0,
    buildTimeMs: 0,
    auxChanged: false,
    pageCount: 0,
    timestamp: '—',
  });

  const cursorLineRef = useRef(cursorLine);
  useEffect(() => {
    cursorLineRef.current = cursorLine;
  }, [cursorLine]);

  const handleCompile = useCallback(
    async (targetScope: CompilationScope = scope, overrideEngine?: TeXEngine) => {
      setIsCompiling(true);
      const activeEngine = overrideEngine || engine;
      try {
        const masterContent = files[rootFileName] ?? files[activeFileName] ?? '';
        let compileSource = masterContent;
        const activeCursorLine = cursorLineRef.current;
        let line = activeCursorLine;

        if (targetScope === 'focus' && activeFileName !== rootFileName) {
          const split = masterContent.split('\\begin{document}');
          const preamble = split[0] || '';
          const subfileContent = files[activeFileName] || '';
          compileSource = `${preamble}\\begin{document}\n${subfileContent}\n\\end{document}`;
          const preambleLines = preamble.split('\n').length;
          line = activeCursorLine + preambleLines;
        }

        const result = await IpcService.compileDocument(
          compileSource,
          activeEngine,
          targetScope,
          line,
          files,
          rootFileName,
          sessionDir
        );

        if (result.pdfBase64) {
          setPdfBase64(result.pdfBase64);
        }

        setDiagnostics(result.diagnostics);
        setTelemetry({
          engine: activeEngine,
          fmtHit: result.usedFmt,
          passes: result.passes,
          buildTimeMs: result.durationMs,
          auxChanged: result.needsRerun,
          pageCount: result.pageCount ?? 0,
          timestamp: new Date().toLocaleTimeString(),
        });
      } catch (err) {
        const text = String(err);
        if (text.startsWith('STALE:')) return;
        console.error('Compilation failed:', err);
        setDiagnostics([{ id: 'compile-failed', severity: 'error', category: 'generic', message: text }]);
      } finally {
        setIsCompiling(false);
      }
    },
    [files, activeFileName, rootFileName, engine, scope, sessionDir]
  );

  const compileRef = useRef(handleCompile);
  useEffect(() => {
    compileRef.current = handleCompile;
  }, [handleCompile]);

  // Live Preview Debounced Compilation on file changes
  useEffect(() => {
    if (!livePreview) return;
    const timer = setTimeout(() => {
      handleCompile(scope);
    }, 650);
    return () => clearTimeout(timer);
  }, [files, livePreview, handleCompile, scope]);

  const changeEngine = useCallback(
    (eng: TeXEngine) => {
      setEngine(eng);
      handleCompile(scope, eng);
    },
    [handleCompile, scope]
  );

  const changeScope = useCallback(
    (next: CompilationScope) => {
      setScope(next);
      handleCompile(next);
    },
    [handleCompile]
  );

  // The .fmt lives in the shadow cache: clearing it and compiling rebuilds the preamble dump
  const handleRebuildFmt = useCallback(async () => {
    setIsCompiling(true);
    try {
      await IpcService.purgeCache();
      await handleCompile();
    } finally {
      setIsCompiling(false);
    }
  }, [handleCompile]);

  const handlePurgeCache = useCallback(async () => {
    try {
      const res = await IpcService.purgeCache();
      notify(res.message, 'success');
    } catch (err) {
      notify(`Không xóa được bộ nhớ đệm: ${err}`, 'error');
    }
  }, []);

  const handleExportPdf = useCallback(async () => {
    try {
      const res = await IpcService.exportPdf();
      notify(`Đã xuất PDF: ${res.exportPath}`, 'success');
    } catch (err) {
      notify(`Không xuất được PDF: ${err}`, 'error');
    }
  }, []);

  // Forward SyncTeX: editor -> PDF
  const handleForwardSearch = useCallback(
    async (line: number) => {
      try {
        const point = await IpcService.synctexForward(activeFileName, line);
        if (point) {
          setSyncHighlight(point);
        }
      } catch (err) {
        console.error('Forward search error:', err);
      }
    },
    [activeFileName]
  );

  // Inverse SyncTeX: PDF click -> editor jump
  const handleInverseSearch = useCallback(
    async (page: number, x: number, y: number) => {
      try {
        const loc = await IpcService.synctexInverse(page, x, y);
        if (loc) {
          onNavigateToLine(loc.line, loc.file);
        }
      } catch (err) {
        console.error('Inverse search error:', err);
      }
    },
    [onNavigateToLine]
  );

  return {
    engine,
    setEngine,
    scope,
    setScope,
    isCompiling,
    pdfBase64,
    syncHighlight,
    diagnostics,
    telemetry,
    compileRef,
    handleCompile,
    changeEngine,
    changeScope,
    handleRebuildFmt,
    handlePurgeCache,
    handleExportPdf,
    handleForwardSearch,
    handleInverseSearch,
  };
}
