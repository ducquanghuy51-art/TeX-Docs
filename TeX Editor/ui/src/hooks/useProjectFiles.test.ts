// @vitest-environment happy-dom
import { act, renderHook } from '@testing-library/react';
import { useCallback, useState } from 'react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { IpcService } from '../services/ipc';
import type { CompilationScope, SessionInfo, TeXEngine } from '../types';
import type { DocumentStyleOption } from '../types/theme';
import { useProjectFiles } from './useProjectFiles';

vi.mock('../services/ipc', () => ({
  IpcService: {
    saveFile: vi.fn(),
    renameFile: vi.fn(),
    removeFile: vi.fn(),
    chooseFiles: vi.fn(),
    addFiles: vi.fn(),
  },
}));

vi.mock('../services/feedback', () => ({
  notify: vi.fn(),
}));

const INITIAL_ROOT = [
  '\\documentclass{report}',
  '\\begin{document}',
  '\\chapter{Intro}',
  '\\include{chapters/ch1}',
  '\\end{document}',
  '',
].join('\n');

const INITIAL_FILES: Record<string, string> = {
  'main.tex': INITIAL_ROOT,
  'chapters/ch1.tex': '\\chapter{Ch1}\nHello\n',
};

function makeSession(files: Record<string, string>): SessionInfo {
  return {
    mode: 'project',
    name: 'demo.ftproj',
    location: '/tmp/demo.ftproj',
    workDir: '/tmp/work',
    rootFile: 'main.tex',
    files,
    assets: [],
  };
}

function useTestProjectFiles(
  handleCompile: (targetScope?: CompilationScope, overrideEngine?: TeXEngine) => Promise<void>,
  onCloseStyleModal: () => void
) {
  const [files, setFiles] = useState<Record<string, string>>(INITIAL_FILES);
  const [openTabs, setOpenTabs] = useState<string[]>(['main.tex', 'chapters/ch1.tex']);
  const [activeFileName, setActiveFileName] = useState<string>('main.tex');
  const [session, setSession] = useState<SessionInfo | null>(() => makeSession(INITIAL_FILES));
  const [engine, setEngine] = useState<TeXEngine>('pdflatex');
  const flushFiles = useCallback(async () => undefined, []);
  const handleSessionUpdate = useCallback(() => undefined, []);

  const actions = useProjectFiles({
    files,
    setFiles,
    setOpenTabs,
    activeFileName,
    setActiveFileName,
    rootFileName: 'main.tex',
    cursorLine: 1,
    setSession,
    flushFiles,
    handleSessionUpdate,
    engine,
    setEngine,
    handleCompile,
    onCloseStyleModal,
  });

  return {
    files,
    openTabs,
    activeFileName,
    session,
    engine,
    actions,
  };
}

describe('useProjectFiles', () => {
  const handleCompile = vi
    .fn<(targetScope?: CompilationScope, overrideEngine?: TeXEngine) => Promise<void>>()
    .mockResolvedValue(undefined);
  const onCloseStyleModal = vi.fn<() => void>();

  beforeEach(() => {
    vi.mocked(IpcService.saveFile).mockResolvedValue({ success: true, message: 'ok' });
    vi.mocked(IpcService.renameFile).mockImplementation(async (from, to) => {
      const next = { ...INITIAL_FILES, [to]: INITIAL_FILES[from] ?? '' };
      delete next[from];
      return makeSession(next);
    });
    vi.mocked(IpcService.removeFile).mockImplementation(async (path) => {
      const next = { ...INITIAL_FILES };
      delete next[path];
      return makeSession(next);
    });
  });

  afterEach(() => {
    vi.useRealTimers();
    vi.clearAllMocks();
  });

  it('handleProjectCreateFile creates slugged file, updates main.tex, openTabs, and activeFileName', async () => {
    const { result } = renderHook(() => useTestProjectFiles(handleCompile, onCloseStyleModal));

    await act(async () => {
      await result.current.actions.handleProjectCreateFile('Chương Hai');
    });

    expect(IpcService.saveFile).toHaveBeenCalledWith('chuong-hai.tex', expect.stringContaining('\\chapter{Chương Hai}'));
    expect(IpcService.saveFile).toHaveBeenCalledWith('main.tex', expect.stringContaining('\\include{chuong-hai}'));
    expect(result.current.files['chuong-hai.tex']).toContain('\\chapter{Chương Hai}');
    expect(result.current.files['main.tex']).toContain('\\include{chuong-hai}');
    expect(result.current.openTabs).toContain('chuong-hai.tex');
    expect(result.current.activeFileName).toBe('chuong-hai.tex');
  });

  it('handleProjectRenameFile renames file, rewrites include in main.tex, and updates tabs', async () => {
    const { result } = renderHook(() => useTestProjectFiles(handleCompile, onCloseStyleModal));

    await act(async () => {
      result.current.actions.handleSelectFile('chapters/ch1.tex');
    });
    await act(async () => {
      await result.current.actions.handleProjectRenameFile('chapters/ch1.tex', 'chapters/intro.tex');
    });

    expect(IpcService.renameFile).toHaveBeenCalledWith('chapters/ch1.tex', 'chapters/intro.tex');
    expect(result.current.files['chapters/ch1.tex']).toBeUndefined();
    expect(result.current.files['chapters/intro.tex']).toBe('\\chapter{Ch1}\nHello\n');
    expect(result.current.files['main.tex']).toContain('\\include{chapters/intro}');
    expect(result.current.files['main.tex']).not.toContain('\\include{chapters/ch1}');
    expect(result.current.openTabs).toEqual(['main.tex', 'chapters/intro.tex']);
    expect(result.current.activeFileName).toBe('chapters/intro.tex');
  });

  it('handleProjectDeleteFile deletes file, strips include, resets activeFileName, and blocks deleting root', async () => {
    const { result } = renderHook(() => useTestProjectFiles(handleCompile, onCloseStyleModal));

    await act(async () => {
      result.current.actions.handleSelectFile('chapters/ch1.tex');
    });
    await act(async () => {
      await result.current.actions.handleProjectDeleteFile('chapters/ch1.tex');
    });

    expect(IpcService.removeFile).toHaveBeenCalledWith('chapters/ch1.tex');
    expect(result.current.files['chapters/ch1.tex']).toBeUndefined();
    expect(result.current.files['main.tex']).not.toContain('\\include{chapters/ch1}');
    expect(result.current.openTabs).toEqual(['main.tex']);
    expect(result.current.activeFileName).toBe('main.tex');

    await expect(result.current.actions.handleProjectDeleteFile('main.tex')).rejects.toThrow('Không xoá được tệp gốc');
  });

  it('handleToggleUsepackage enables idempotently and disables packages in root file', async () => {
    const { result } = renderHook(() => useTestProjectFiles(handleCompile, onCloseStyleModal));

    await act(async () => {
      result.current.actions.handleToggleUsepackage('amsmath', true);
    });
    expect(result.current.files['main.tex']).toContain('\\usepackage{amsmath}\n\n\\begin{document}');

    const afterEnable = result.current.files['main.tex'];
    await act(async () => {
      result.current.actions.handleToggleUsepackage('amsmath', true);
    });
    expect(result.current.files['main.tex']).toBe(afterEnable);

    await act(async () => {
      result.current.actions.handleToggleUsepackage('amsmath', false);
    });
    expect(result.current.files['main.tex']).not.toContain('\\usepackage{amsmath}');
  });

  it('handleApplyStyle inserts style packages, switches engine, closes modal, and triggers compile', async () => {
    vi.useFakeTimers();
    const { result } = renderHook(() => useTestProjectFiles(handleCompile, onCloseStyleModal));

    const style: DocumentStyleOption = {
      id: 'academic-book',
      categoryId: 'book',
      name: 'Academic',
      englishName: 'Academic',
      badge: 'Book',
      primaryColor: '#111111',
      accentColor: '#222222',
      fontType: 'serif',
      fontName: 'Latin Modern',
      description: 'Test style',
      features: [],
      documentClass: 'book',
      classOptions: '11pt',
      themeStyleParam: 'academic',
      requiredEngine: 'xelatex',
      sampleTemplate: '',
    };

    await act(async () => {
      result.current.actions.handleApplyStyle(style);
    });

    expect(result.current.engine).toBe('xelatex');
    expect(onCloseStyleModal).toHaveBeenCalledTimes(1);
    expect(result.current.files['main.tex']).toContain('\\usepackage{fastcolors}');
    expect(result.current.files['main.tex']).toContain('\\usepackage{fasttypography}');
    expect(result.current.files['main.tex']).toContain('\\usepackage[type=book,style=academic]{fasttheme}');

    await act(async () => {
      await vi.advanceTimersByTimeAsync(200);
    });

    expect(handleCompile).toHaveBeenCalledWith('full', 'xelatex');
  });
});
