// @vitest-environment happy-dom
import { act, renderHook } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { IpcService } from '../services/ipc';
import type { CompileResult } from '../types';
import { useCompiler } from './useCompiler';

vi.mock('../services/ipc', () => ({
  IpcService: {
    compileDocument: vi.fn(),
    purgeCache: vi.fn(),
    exportPdf: vi.fn(),
    synctexForward: vi.fn(),
    synctexInverse: vi.fn(),
  },
}));

vi.mock('../services/feedback', () => ({
  notify: vi.fn(),
}));

const mockCompileResult: CompileResult = {
  success: true,
  pdfBase64: 'JVBERi0xLjQ=',
  durationMs: 42,
  passes: 2,
  usedFmt: true,
  diagnostics: [
    {
      id: 'warn-1',
      severity: 'warning',
      category: 'box_warning',
      message: 'Overfull \\hbox',
      file: 'main.tex',
      line: 10,
    },
  ],
  needsRerun: false,
  pageCount: 3,
};

describe('useCompiler', () => {
  beforeEach(() => {
    vi.useFakeTimers();
    vi.mocked(IpcService.compileDocument).mockResolvedValue(mockCompileResult);
    vi.mocked(IpcService.purgeCache).mockResolvedValue({ success: true, message: 'ok' });
    vi.mocked(IpcService.exportPdf).mockResolvedValue({ success: true, exportPath: '/tmp/out.pdf' });
  });

  afterEach(() => {
    vi.useRealTimers();
    vi.clearAllMocks();
  });

  it('compiles document and updates pdfBase64, diagnostics, and telemetry', async () => {
    const files = { 'main.tex': '\\documentclass{article}\n\\begin{document}\nHi\n\\end{document}' };
    const onNavigateToLine = vi.fn();

    const { result } = renderHook(() =>
      useCompiler({
        files,
        activeFileName: 'main.tex',
        rootFileName: 'main.tex',
        cursorLine: 3,
        sessionDir: '/tmp/proj',
        onNavigateToLine,
      })
    );

    await act(async () => {
      await result.current.handleCompile();
    });

    expect(IpcService.compileDocument).toHaveBeenCalledWith(
      files['main.tex'],
      'pdflatex',
      'full',
      3,
      files,
      'main.tex',
      '/tmp/proj'
    );
    expect(result.current.pdfBase64).toBe('JVBERi0xLjQ=');
    expect(result.current.diagnostics).toEqual(mockCompileResult.diagnostics);
    expect(result.current.telemetry).toMatchObject({
      engine: 'pdflatex',
      fmtHit: true,
      passes: 2,
      buildTimeMs: 42,
      auxChanged: false,
      pageCount: 3,
    });
  });

  it('changeEngine updates engine state and triggers compilation with the new engine', async () => {
    const files = { 'main.tex': '\\documentclass{article}\n\\begin{document}\nHi\n\\end{document}' };

    const { result } = renderHook(() =>
      useCompiler({
        files,
        activeFileName: 'main.tex',
        rootFileName: 'main.tex',
        cursorLine: 1,
        onNavigateToLine: vi.fn(),
      })
    );

    await act(async () => {
      result.current.changeEngine('xelatex');
      await Promise.resolve();
    });

    expect(result.current.engine).toBe('xelatex');
    expect(IpcService.compileDocument).toHaveBeenCalledWith(
      files['main.tex'],
      'xelatex',
      'full',
      1,
      files,
      'main.tex',
      undefined
    );
  });

  it('changeScope updates scope state and triggers compilation with the new scope', async () => {
    const files = { 'main.tex': '\\documentclass{article}\n\\begin{document}\nHi\n\\end{document}' };

    const { result } = renderHook(() =>
      useCompiler({
        files,
        activeFileName: 'main.tex',
        rootFileName: 'main.tex',
        cursorLine: 5,
        onNavigateToLine: vi.fn(),
      })
    );

    await act(async () => {
      result.current.changeScope('focus');
      await Promise.resolve();
    });

    expect(result.current.scope).toBe('focus');
    expect(IpcService.compileDocument).toHaveBeenCalledWith(
      files['main.tex'],
      'pdflatex',
      'focus',
      5,
      files,
      'main.tex',
      undefined
    );
  });

  it('does not trigger redundant live-preview compilation when only cursorLine changes in full scope', async () => {
    const stableFiles = { 'main.tex': '\\documentclass{article}\n\\begin{document}\nHi\n\\end{document}' };
    const onNavigateToLine = vi.fn();

    const { result, rerender } = renderHook(
      ({ cursorLine }: { cursorLine: number }) =>
        useCompiler({
          files: stableFiles,
          activeFileName: 'main.tex',
          rootFileName: 'main.tex',
          cursorLine,
          onNavigateToLine,
        }),
      { initialProps: { cursorLine: 1 } }
    );

    await act(async () => {
      await vi.advanceTimersByTimeAsync(700);
    });
    expect(IpcService.compileDocument).toHaveBeenCalledTimes(1);

    rerender({ cursorLine: 25 });
    rerender({ cursorLine: 40 });

    await act(async () => {
      await vi.advanceTimersByTimeAsync(1000);
    });
    expect(IpcService.compileDocument).toHaveBeenCalledTimes(1);

    await act(async () => {
      await result.current.handleCompile();
    });
    expect(IpcService.compileDocument).toHaveBeenCalledTimes(2);
    expect(IpcService.compileDocument).toHaveBeenLastCalledWith(
      stableFiles['main.tex'],
      'pdflatex',
      'full',
      40,
      stableFiles,
      'main.tex',
      undefined
    );
  });
});
