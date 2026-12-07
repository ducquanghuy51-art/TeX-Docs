import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { FEATURES } from '../config/features';
import { DEFAULT_FILES, DEFAULT_TABS } from '../data/defaultDocument';
import { loadDemoFiles, type DemoProject } from '../data/demoProjects';
import { notify } from '../services/feedback';
import { IpcService } from '../services/ipc';
import type { SessionInfo, TeXEngine } from '../types';

interface UseSessionWorkspaceOptions {
  onEngineChange: (engine: TeXEngine) => void;
  onRequireProjectModal: () => void;
  onFallbackCompile: () => void;
  onCloseModalsForDemo: () => void;
}

export function useSessionWorkspace({
  onEngineChange,
  onRequireProjectModal,
  onFallbackCompile,
  onCloseModalsForDemo,
}: UseSessionWorkspaceOptions) {
  const [files, setFiles] = useState<Record<string, string>>(DEFAULT_FILES);
  const [openTabs, setOpenTabs] = useState<string[]>(DEFAULT_TABS);
  const [activeFileName, setActiveFileName] = useState<string>('document.tex');
  const [session, setSession] = useState<SessionInfo | null>(null);
  const [isSaving, setIsSaving] = useState<boolean>(false);
  const [saveError, setSaveError] = useState<string | null>(null);

  const callbacksRef = useRef({
    onEngineChange,
    onRequireProjectModal,
    onFallbackCompile,
    onCloseModalsForDemo,
  });
  useEffect(() => {
    callbacksRef.current = {
      onEngineChange,
      onRequireProjectModal,
      onFallbackCompile,
      onCloseModalsForDemo,
    };
  });

  const activeSourceCode = files[activeFileName] || '';
  const rootFileName = useMemo(() => {
    if (session && files[session.rootFile] !== undefined) return session.rootFile;
    if (files['document.tex'] !== undefined) return 'document.tex';
    return Object.keys(files).find((f) => /\\documentclass/.test(files[f])) ?? activeFileName;
  }, [session, files, activeFileName]);

  const applySession = useCallback((info: SessionInfo) => {
    setSession(info);
    setSaveError(null);
    setFiles(info.files);
    const names = Object.keys(info.files).sort();
    const root = info.files[info.rootFile] !== undefined ? info.rootFile : names[0];
    setOpenTabs(root ? [root, ...names.filter((n) => n !== root).slice(0, 4)] : []);
    setActiveFileName(root ?? '');
    if (info.engine) callbacksRef.current.onEngineChange(info.engine as TeXEngine);
  }, []);

  /** Saves every open file; throws when saving fails so callers never replace unsaved work. */
  const flushFiles = useCallback(async () => {
    if (!session) return;
    try {
      await IpcService.saveAllFiles(files);
      setSaveError(null);
    } catch (err) {
      setSaveError(String(err));
      throw new Error(`Chưa lưu được các thay đổi nên dừng lại để không mất dữ liệu: ${err}`);
    }
  }, [session, files]);

  // Initial load: the backend restores the last session (or the default workspace folder)
  const fallbackTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const savingDoneTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(() => {
    let isMounted = true;
    IpcService.sessionCurrent()
      .then((info) => {
        if (!isMounted) return;
        applySession(info);
        if (!FEATURES.externalMode && info.mode !== 'project') {
          callbacksRef.current.onRequireProjectModal();
        }
      })
      .catch((err) => {
        console.warn('Could not restore working session, using built-in sample:', err);
        if (isMounted) {
          fallbackTimerRef.current = setTimeout(() => callbacksRef.current.onFallbackCompile(), 120);
        }
      });
    return () => {
      isMounted = false;
      if (fallbackTimerRef.current) clearTimeout(fallbackTimerRef.current);
    };
  }, [applySession]);

  /** Same session, changed file set (add/remove/root): keep unsaved editor text of surviving files. */
  const handleSessionUpdate = useCallback((info: SessionInfo) => {
    setSession(info);
    setFiles((prev) => Object.fromEntries(Object.entries(info.files).map(([k, v]) => [k, prev[k] ?? v])));
    setOpenTabs((prev) => prev.filter((t) => t in info.files));
  }, []);

  // Debounced auto-save: to disk (external mode) or into the .ftproj (project mode)
  useEffect(() => {
    if (!session || !activeSourceCode || !activeFileName) return;
    const timer = setTimeout(async () => {
      setIsSaving(true);
      try {
        await IpcService.saveFile(activeFileName, activeSourceCode);
        setSaveError(null);
      } catch (err) {
        console.error('Auto-save error:', err);
        setSaveError(String(err));
      } finally {
        if (savingDoneTimerRef.current) clearTimeout(savingDoneTimerRef.current);
        savingDoneTimerRef.current = setTimeout(() => setIsSaving(false), 250);
      }
    }, 700);
    return () => clearTimeout(timer);
  }, [session, activeSourceCode, activeFileName]);

  useEffect(() => {
    return () => {
      if (savingDoneTimerRef.current) clearTimeout(savingDoneTimerRef.current);
    };
  }, []);

  /** Switches to a demo project or package guide: the copy made earlier if it still opens, otherwise a new one. */
  const openDemo = useCallback(
    async (demo: DemoProject) => {
      callbacksRef.current.onCloseModalsForDemo();
      try {
        await flushFiles();
        const earlier = (await IpcService.recentSessions()).find((r) => r.kind === 'project' && r.name === demo.name);
        let info = earlier ? await IpcService.openRecent(earlier).catch(() => null) : null;
        if (!info) {
          const demoFiles = await loadDemoFiles(demo);
          const path = await IpcService.suggestProjectPath(demo.name);
          info = await IpcService.createProject(path, demo.name, demo.engine, demoFiles, demo.root);
        }
        applySession(info);
      } catch (err) {
        notify(`Không mở được dự án mẫu: ${err}`, 'error');
      }
    },
    [flushFiles, applySession]
  );

  return {
    files,
    setFiles,
    openTabs,
    setOpenTabs,
    activeFileName,
    setActiveFileName,
    session,
    setSession,
    isSaving,
    saveError,
    activeSourceCode,
    rootFileName,
    hasProject: session?.mode === 'project',
    applySession,
    flushFiles,
    handleSessionUpdate,
    openDemo,
  };
}
