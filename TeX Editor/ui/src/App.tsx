import React, { Suspense, lazy, useState, useEffect, useCallback, useDeferredValue, useMemo, useRef } from 'react';
import { FileCode2, X } from 'lucide-react';
import { TopBar } from './components/layout/TopBar';
import { Sidebar } from './components/layout/Sidebar';
import { OutlineTree } from './components/panels/OutlineTree';
import { ProjectTab } from './components/panels/ProjectTab';
import { AllFilesDropdown } from './components/menus/AllFilesDropdown';
import { LatexMonacoEditor } from './components/editor/LatexMonacoEditor';
import { PdfSyncViewport } from './components/editor/pdf/PdfSyncViewport';
import { TelemetryStatusBar } from './components/layout/TelemetryStatusBar';
import { DiagnosticDrawer } from './components/editor/DiagnosticDrawer';
import type { WorkspaceTab } from './components/modals/workspace/utils';
import { SessionPanel } from './components/panels/SessionPanel';
import { ProjectFilesPanel } from './components/panels/ProjectFilesPanel';
import { FEATURES } from './config/features';
import { demoForStyle } from './data/demoProjects';
import { IpcService } from './services/ipc';
import { useSessionWorkspace } from './hooks/useSessionWorkspace';
import { useCompiler } from './hooks/useCompiler';
import { useProjectFiles } from './hooks/useProjectFiles';
import { useGlobalShortcuts } from './hooks/useGlobalShortcuts';
import { ToastContainer } from './components/ui/ToastContainer';
import { ConfirmDialog } from './components/ui/ConfirmDialog';
import type { ActiveFocusBlock, TeXEngine } from './types';

const CommandPalette = lazy(() =>
  import('./components/modals/CommandPalette').then((m) => ({ default: m.CommandPalette }))
);
const LibraryManagerModal = lazy(() =>
  import('./components/modals/library/LibraryManagerModal').then((m) => ({ default: m.LibraryManagerModal }))
);
const DocumentStyleModal = lazy(() =>
  import('./components/modals/DocumentStyleModal').then((m) => ({ default: m.DocumentStyleModal }))
);
const WorkspaceModal = lazy(() =>
  import('./components/modals/workspace/WorkspaceModal').then((m) => ({ default: m.WorkspaceModal }))
);

export const App: React.FC = () => {
  const [workspaceOpen, setWorkspaceOpen] = useState<boolean>(false);
  const [workspaceTab, setWorkspaceTab] = useState<WorkspaceTab>('current');
  const [cursorLine, setCursorLine] = useState<number>(16);
  const [highlightedLine, setHighlightedLine] = useState<number | undefined>(undefined);

  const [sidebarOpen, setSidebarOpen] = useState<boolean>(true);
  const [commandPaletteOpen, setCommandPaletteOpen] = useState<boolean>(false);
  const [diagnosticsDrawerOpen, setDiagnosticsDrawerOpen] = useState<boolean>(false);
  const [overfullHighlight, setOverfullHighlight] = useState<boolean>(true);
  const [packageEditorOpen, setPackageEditorOpen] = useState<boolean>(false);
  const [styleModalOpen, setStyleModalOpen] = useState<boolean>(false);

  const engineSetterRef = useRef<(eng: TeXEngine) => void>(() => {});
  const fallbackCompileRef = useRef<() => void>(() => {});

  const {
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
    hasProject,
    applySession,
    flushFiles,
    handleSessionUpdate,
    openDemo,
  } = useSessionWorkspace({
    onEngineChange: (eng) => engineSetterRef.current(eng),
    onRequireProjectModal: () => {
      setWorkspaceTab('create');
      setWorkspaceOpen(true);
    },
    onFallbackCompile: () => fallbackCompileRef.current(),
    onCloseModalsForDemo: () => {
      setStyleModalOpen(false);
      setPackageEditorOpen(false);
    },
  });

  const highlightTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  useEffect(() => {
    return () => {
      if (highlightTimerRef.current) clearTimeout(highlightTimerRef.current);
    };
  }, []);

  const handleNavigateToLine = useCallback(
    (line: number, targetFile?: string) => {
      if (targetFile && targetFile !== activeFileName && files[targetFile] !== undefined) {
        setActiveFileName(targetFile);
      }
      setHighlightedLine(line);
      if (highlightTimerRef.current) clearTimeout(highlightTimerRef.current);
      highlightTimerRef.current = setTimeout(() => setHighlightedLine(undefined), 1200);
    },
    [activeFileName, files, setActiveFileName]
  );

  const compiler = useCompiler({
    files,
    activeFileName,
    rootFileName,
    cursorLine,
    sessionDir: session?.workDir,
    onNavigateToLine: handleNavigateToLine,
  });

  useEffect(() => {
    engineSetterRef.current = compiler.setEngine;
    fallbackCompileRef.current = () => compiler.compileRef.current();
  }, [compiler.setEngine, compiler.compileRef]);

  const closeStyleModal = useCallback(() => setStyleModalOpen(false), []);

  const fileActions = useProjectFiles({
    files,
    setFiles,
    setOpenTabs,
    activeFileName,
    setActiveFileName,
    rootFileName,
    cursorLine,
    setSession,
    flushFiles,
    handleSessionUpdate,
    engine: compiler.engine,
    setEngine: compiler.setEngine,
    handleCompile: compiler.handleCompile,
    onCloseStyleModal: closeStyleModal,
  });

  const deferredFiles = useDeferredValue(files);
  const deferredActiveSource = useDeferredValue(activeSourceCode);

  const { outline, packages } = useMemo(() => {
    const masterContent = deferredFiles[rootFileName] || deferredActiveSource;
    return IpcService.parseOutline(masterContent, deferredFiles, rootFileName);
  }, [deferredFiles, deferredActiveSource, rootFileName]);

  const activeFocusBlock: ActiveFocusBlock = useMemo(() => {
    return IpcService.findActiveBlock(deferredActiveSource, cursorLine);
  }, [deferredActiveSource, cursorLine]);

  const openWorkspace = useCallback((tab: WorkspaceTab) => {
    setWorkspaceTab(tab);
    setWorkspaceOpen(true);
  }, []);

  const openStyles = useCallback(() => setStyleModalOpen(true), []);
  const openLibrary = useCallback(() => setPackageEditorOpen(true), []);
  const toggleDiagnostics = useCallback(() => setDiagnosticsDrawerOpen((prev) => !prev), []);
  const toggleOverfull = useCallback(() => setOverfullHighlight((prev) => !prev), []);
  const toggleSidebar = useCallback(() => setSidebarOpen((prev) => !prev), []);

  const handleTabWheel = (e: React.WheelEvent<HTMLDivElement>) => {
    if (e.deltaY !== 0) {
      e.currentTarget.scrollLeft += e.deltaY * 0.8;
    }
  };

  useGlobalShortcuts({
    disabled: styleModalOpen || workspaceOpen || packageEditorOpen,
    onExportPdf: compiler.handleExportPdf,
    onToggleDiagnostics: toggleDiagnostics,
    onToggleCommandPalette: () => setCommandPaletteOpen((prev) => !prev),
    onToggleLibrary: () => setPackageEditorOpen((prev) => !prev),
    onToggleSidebar: toggleSidebar,
    onCompileFull: () => {
      compiler.setScope('full');
      compiler.handleCompile('full');
    },
    onCompileFocus: () => {
      compiler.setScope('focus');
      compiler.handleCompile('focus');
    },
  });

  return (
    <div className="w-screen h-screen bg-surface-base text-[#FAFAFA] flex flex-col overflow-hidden font-sans select-none">
      <TopBar
        session={session}
        isSaving={isSaving}
        saveError={saveError}
        engine={compiler.engine}
        onEngineChange={compiler.changeEngine}
        scope={compiler.scope}
        onScopeChange={compiler.changeScope}
        isCompiling={compiler.isCompiling}
        onCompile={() => compiler.handleCompile(compiler.scope)}
        onExport={compiler.handleExportPdf}
        onInsertSnippet={fileActions.handleInsertSnippet}
        sidebarOpen={sidebarOpen}
        onToggleSidebar={toggleSidebar}
        onOpenPalette={() => setCommandPaletteOpen(true)}
        onOpenWorkspace={() => openWorkspace('current')}
        onCreateProject={() => openWorkspace('create')}
        onOpenStyles={openStyles}
        onOpenLibrary={openLibrary}
        onOpenDiagnostics={toggleDiagnostics}
        onRebuildFmt={compiler.handleRebuildFmt}
        onPurgeCache={compiler.handlePurgeCache}
        overfullHighlight={overfullHighlight}
        onToggleOverfull={toggleOverfull}
      />

      <div className="flex-1 w-full flex overflow-hidden relative">
        <Sidebar
          isOpen={sidebarOpen}
          outlineCount={outline.length}
          header={
            <SessionPanel
              mode={session?.mode}
              name={session?.name}
              location={session?.location}
              onSwitchMode={(mode) => openWorkspace(mode === session?.mode ? 'current' : mode === 'project' ? 'open' : 'external')}
              onOpenSession={() => openWorkspace('current')}
              onCreateProject={() => openWorkspace('create')}
              onOpenProject={() => openWorkspace('open')}
            />
          }
          projectTab={
            <ProjectTab
              filesPanel={
                hasProject ? (
                  <ProjectFilesPanel
                    files={files}
                    rootFile={rootFileName}
                    activeFileName={activeFileName}
                    onOpen={fileActions.handleSelectFile}
                    onCreate={fileActions.handleProjectCreateFile}
                    onCreateFromTemplate={fileActions.handleProjectCreateFromTemplate}
                    onAddFiles={fileActions.handleQuickAddFiles}
                    onRename={fileActions.handleProjectRenameFile}
                    onDelete={fileActions.handleProjectDeleteFile}
                    onMove={fileActions.handleProjectMoveFile}
                    onToggleCompile={fileActions.handleProjectToggleCompile}
                  />
                ) : undefined
              }
              files={files}
              assets={session?.assets ?? []}
              rootFileName={rootFileName}
              packages={packages}
              onSelectFile={fileActions.handleSelectFile}
              onNavigateToLine={handleNavigateToLine}
              onOpenStyles={openStyles}
              onOpenLibrary={openLibrary}
            />
          }
          outlineTab={
            <OutlineTree
              outline={outline}
              rootFileName={rootFileName}
              activeFileName={activeFileName}
              currentLine={cursorLine}
              onNavigateToLine={handleNavigateToLine}
              onSelectFile={fileActions.handleSelectFile}
            />
          }
        />

        {/* Editor with its tab bar */}
        <div className="flex-1 h-full min-w-[320px] border-r border-white/[0.08] flex flex-col relative bg-surface-base">
          <div className="h-[32px] min-h-[32px] bg-surface-bar border-b border-white/[0.08] flex items-center gap-1 px-2 select-none relative z-20">
            <div onWheel={handleTabWheel} className="flex-1 flex items-center gap-1 overflow-x-auto no-scrollbar scroll-smooth h-full">
              {openTabs.map((fName) => {
                const isActive = fName === activeFileName;
                const isRoot = fName === rootFileName;
                return (
                  <div
                    key={fName}
                    onClick={() => setActiveFileName(fName)}
                    title={fName}
                    className={`group flex items-center gap-1.5 px-2.5 py-1 rounded-t text-xs font-mono border-t-2 shrink-0 cursor-pointer max-w-[180px] ${
                      isActive
                        ? 'bg-surface-base text-zinc-100 border-indigo-500 font-semibold'
                        : 'text-zinc-400 hover:text-zinc-200 hover:bg-white/[0.03] border-transparent'
                    }`}
                  >
                    <FileCode2 size={12} className={isRoot ? 'text-indigo-400 shrink-0' : 'text-zinc-500 shrink-0'} />
                    <span className="truncate whitespace-nowrap">{fName}</span>
                    {isRoot ? (
                      <span className="text-[9px] px-1 rounded bg-indigo-500/20 text-indigo-300 uppercase font-bold shrink-0">gốc</span>
                    ) : (
                      <button
                        onClick={(e) => {
                          e.stopPropagation();
                          fileActions.handleCloseTab(fName);
                        }}
                        title="Đóng tab"
                        className="opacity-0 group-hover:opacity-100 hover:bg-white/[0.1] rounded p-0.5 text-zinc-500 hover:text-zinc-200 shrink-0"
                      >
                        <X size={10} />
                      </button>
                    )}
                  </div>
                );
              })}
            </div>
            <AllFilesDropdown
              files={files}
              rootFileName={rootFileName}
              openTabs={openTabs}
              activeFileName={activeFileName}
              onSelectFile={fileActions.handleSelectFile}
              onCloseTab={fileActions.handleCloseTab}
              onCloseOtherTabs={fileActions.handleCloseOtherTabs}
            />
          </div>

          <div className="flex-1 relative overflow-hidden">
            <LatexMonacoEditor
              value={activeSourceCode}
              onChange={fileActions.updateSourceCode}
              diagnostics={compiler.diagnostics}
              scope={compiler.scope}
              activeFocusBlock={activeFocusBlock}
              onCursorChange={setCursorLine}
              onForwardSearch={compiler.handleForwardSearch}
              highlightedLine={highlightedLine}
            />
          </div>
        </div>

        {/* PDF preview with SyncTeX */}
        <div className="flex-1 h-full min-w-[360px] relative">
          <PdfSyncViewport
            pdfBase64={compiler.pdfBase64}
            scope={compiler.scope}
            syncHighlight={compiler.syncHighlight}
            onInverseSearch={compiler.handleInverseSearch}
            overfullHighlight={overfullHighlight}
            diagnostics={compiler.diagnostics}
            buildTimeMs={compiler.telemetry.buildTimeMs}
            activeFocusBlock={activeFocusBlock}
            activeFileName={activeFileName}
            pageCount={compiler.telemetry.pageCount}
          />
        </div>

        <DiagnosticDrawer
          isOpen={diagnosticsDrawerOpen}
          onClose={() => setDiagnosticsDrawerOpen(false)}
          diagnostics={compiler.diagnostics}
          onNavigateToLine={(line, file) => {
            handleNavigateToLine(line, file);
            setDiagnosticsDrawerOpen(false);
          }}
        />
      </div>

      <TelemetryStatusBar
        telemetry={compiler.telemetry}
        diagnostics={compiler.diagnostics}
        scope={compiler.scope}
        isCompiling={compiler.isCompiling}
        cursorLine={cursorLine}
        activeFileName={activeFileName}
        sessionMode={FEATURES.externalMode || hasProject ? session?.mode : undefined}
        sessionName={session?.name}
        sessionLocation={session?.location}
        onOpenDiagnostics={toggleDiagnostics}
        onOpenWorkspace={() => openWorkspace('current')}
      />

      <Suspense fallback={null}>
        {commandPaletteOpen && (
          <CommandPalette
            onClose={() => setCommandPaletteOpen(false)}
            onCompile={() => compiler.handleCompile(compiler.scope)}
            onSelectEngine={compiler.changeEngine}
            onSelectScope={compiler.changeScope}
            onExportPdf={compiler.handleExportPdf}
            onRebuildFmt={compiler.handleRebuildFmt}
            onPurgeCache={compiler.handlePurgeCache}
            onInsertSnippet={fileActions.handleInsertSnippet}
            onForwardSearch={() => compiler.handleForwardSearch(cursorLine)}
            onOpenDiagnostics={() => setDiagnosticsDrawerOpen(true)}
            onToggleOverfull={toggleOverfull}
            onOpenWorkspace={() => openWorkspace('current')}
            onCreateProject={() => openWorkspace('create')}
            onOpenStyles={openStyles}
            onOpenLibrary={openLibrary}
            onToggleSidebar={toggleSidebar}
          />
        )}

        {packageEditorOpen && (
          <LibraryManagerModal
            onClose={() => setPackageEditorOpen(false)}
            activePackages={packages.map((p) => p.name)}
            rootFileName={rootFileName}
            activeFileName={activeFileName}
            onToggleUsepackage={fileActions.handleToggleUsepackage}
            onInsertSnippet={fileActions.handleInsertSnippet}
            onOpenGuide={openDemo}
          />
        )}

        {styleModalOpen && (
          <DocumentStyleModal
            onClose={() => setStyleModalOpen(false)}
            rootFileName={rootFileName}
            rootSource={files[rootFileName] ?? ''}
            onApplyStyle={fileActions.handleApplyStyle}
            onOpenDemo={(style) => {
              const demo = demoForStyle(style.id);
              if (demo) openDemo(demo);
            }}
          />
        )}

        {workspaceOpen && (
          <WorkspaceModal
            initialTab={workspaceTab}
            onClose={() => setWorkspaceOpen(false)}
            session={session}
            engine={compiler.engine}
            onBeforeSwitch={flushFiles}
            onSessionChange={applySession}
            onSessionUpdate={handleSessionUpdate}
          />
        )}
      </Suspense>

      <ToastContainer />
      <ConfirmDialog />
    </div>
  );
};

export default App;
