import type {
  BuiltinPackageItem,
  CompileResult,
  RecentSession,
  SessionInfo,
  SessionWithReport,
  SourceLocation,
  TransferReport,
  SyncPoint,
  TeXEngine,
} from '../../types';
import { callIpc } from './client';

export const ipcCommands = {
  /**
   * Compiles LaTeX source with format dump caching or focus block isolation.
   */
  async compileDocument(
    sourceText: string,
    engine: TeXEngine,
    scope: 'full' | 'focus',
    cursorLine: number,
    files?: Record<string, string>,
    activeFile?: string,
    /** `workDir` of the session this request belongs to; a request outliving its session is rejected with "STALE:". */
    sessionDir?: string
  ): Promise<CompileResult> {
    return callIpc<CompileResult>('compile_document', {
      source: sourceText,
      engine,
      scope,
      cursorLine,
      files,
      activeFile,
      sessionDir,
    });
  },

  // ---------------------------------------------------------------------------
  // Native file dialogs
  // ---------------------------------------------------------------------------

  async chooseProjectDirectory(): Promise<string | null> {
    return callIpc<string | null>('choose_project_directory');
  },

  async chooseTexFile(): Promise<string | null> {
    return callIpc<string | null>('choose_tex_file');
  },

  async chooseFiles(): Promise<string[]> {
    return callIpc<string[]>('choose_files');
  },

  async chooseProjectFile(): Promise<string | null> {
    return callIpc<string | null>('choose_project_file');
  },

  /** Free path ~/.fasttex/projects/<name>.ftproj for a new project (no dialog). */
  async suggestProjectPath(name: string): Promise<string> {
    return callIpc<string>('suggest_project_path', { name });
  },

  /** Save dialog for a new .ftproj; suggests ~/.fasttex/projects/<name>.ftproj. */
  async chooseNewProjectPath(name: string): Promise<string | null> {
    return callIpc<string | null>('choose_new_project_path', { name });
  },

  // ---------------------------------------------------------------------------
  // Working session: external files (mode 1) or .ftproj project (mode 2)
  // ---------------------------------------------------------------------------

  async sessionCurrent(): Promise<SessionInfo> {
    return callIpc<SessionInfo>('session_current');
  },

  async recentSessions(): Promise<RecentSession[]> {
    return callIpc<RecentSession[]>('recent_sessions');
  },

  /** Mode 1: open a root .tex on disk together with the files it \input's. */
  async openExternalFile(path: string): Promise<SessionInfo> {
    return callIpc<SessionInfo>('open_external_file', { path });
  },

  /** Mode 1: open every LaTeX source of a folder on disk. */
  async openExternalFolder(path: string): Promise<SessionInfo> {
    return callIpc<SessionInfo>('open_external_folder', { path });
  },

  /** Mode 2: create a .ftproj project file; without `files` a blank article is used. */
  async createProject(
    path: string,
    name: string,
    engine?: string,
    files?: Record<string, string>,
    rootFile?: string
  ): Promise<SessionInfo> {
    return callIpc<SessionInfo>('create_project', { path, name, engine, files, rootFile });
  },

  async openProjectFile(path: string): Promise<SessionInfo> {
    return callIpc<SessionInfo>('open_project_file', { path });
  },

  async openRecent(entry: RecentSession): Promise<SessionInfo> {
    return callIpc<SessionInfo>('open_recent', { kind: entry.kind, path: entry.path });
  },

  /** Mode 1 -> 2: copy a root .tex (with dependencies and figures) or a folder into a new project. */
  async importToProject(source: string, dest: string, name: string, engine?: string): Promise<SessionWithReport> {
    return callIpc<SessionWithReport>('import_to_project', { source, dest, name, engine });
  },

  /** Mode 2 -> 1: write all project files into a folder. Rejects with `EXISTS:` unless `overwrite`. */
  async exportProject(destDir: string, overwrite = false): Promise<TransferReport> {
    return callIpc<TransferReport>('export_project', { destDir, overwrite });
  },

  /** External: add files to the session. Project: copy them into the .ftproj (optionally into a subfolder). */
  async addFiles(paths: string[], targetDir?: string): Promise<SessionWithReport> {
    return callIpc<SessionWithReport>('add_files', { paths, targetDir });
  },

  /** Project: rename/move inside the .ftproj (fails if `to` exists). External: rename on disk. */
  async renameFile(from: string, to: string): Promise<SessionInfo> {
    return callIpc<SessionInfo>('rename_file', { from, to });
  },

  /** External: stop tracking the file (disk untouched). Project: delete it from the .ftproj. */
  async removeFile(relPath: string): Promise<SessionInfo> {
    return callIpc<SessionInfo>('remove_file', { relPath });
  },

  async setRootFile(relPath: string): Promise<SessionInfo> {
    return callIpc<SessionInfo>('set_root_file', { relPath });
  },

  /** Saves into the external file on disk or into the open .ftproj, depending on the mode. */
  async saveFile(relPath: string, content: string): Promise<{ success: boolean; message: string }> {
    return callIpc<{ success: boolean; message: string }>('save_file', { relPath, content });
  },

  async saveAllFiles(files: Record<string, string>): Promise<{ success: boolean; message: string }> {
    return callIpc<{ success: boolean; message: string }>('save_all_files', { files });
  },

  /**
   * Forward Search: source (file, line, col) -> rendered PDF (page, x, y, width, height)
   */
  async synctexForward(
    file: string,
    line: number,
    col?: number
  ): Promise<SyncPoint | null> {
    return callIpc<SyncPoint | null>('synctex_forward', { file, line, col });
  },

  /**
   * Inverse Search: clicked PDF coordinate (page, x, y) -> source (file, line)
   */
  async synctexInverse(
    page: number,
    x: number,
    y: number
  ): Promise<SourceLocation | null> {
    return callIpc<SourceLocation | null>('synctex_inverse', { page, x, y });
  },

  /**
   * Purges auxiliary files and cached .fmt precompiled memory images.
   */
  async purgeCache(): Promise<{ success: boolean; message: string }> {
    return callIpc<{ success: boolean; message: string }>('purge_cache');
  },

  /**
   * Exports compiled PDF to user's root workspace without auxiliary clutter.
   */
  async exportPdf(): Promise<{ success: boolean; exportPath: string }> {
    return callIpc<{ success: boolean; exportPath: string }>('export_pdf');
  },

  /**
   * Lists all builtin and user-defined packages from ~/.fasttex/packages.
   */
  async listBuiltinPackages(): Promise<BuiltinPackageItem[]> {
    return callIpc<BuiltinPackageItem[]>('list_builtin_packages');
  },

  /**
   * Reads raw LaTeX .sty package content.
   */
  async readPackageContent(fileName: string): Promise<string> {
    return callIpc<string>('read_package_content', { fileName });
  },

  /**
   * Saves or creates a custom package .sty into ~/.fasttex/packages.
   */
  async saveBuiltinPackage(fileName: string, content: string): Promise<{ success: boolean; message: string }> {
    return callIpc<{ success: boolean; message: string }>('save_builtin_package', { fileName, content });
  },

  /**
   * Opens the ~/.fasttex/packages directory in OS File Explorer.
   */
  async openPackagesDirectory(): Promise<{ success: boolean; message: string }> {
    return callIpc<{ success: boolean; message: string }>('open_packages_directory');
  },

  /**
   * Deletes a custom package .sty from ~/.fasttex/packages.
   */
  async deleteBuiltinPackage(fileName: string): Promise<{ success: boolean; message: string }> {
    return callIpc<{ success: boolean; message: string }>('delete_builtin_package', { fileName });
  },

  /**
   * Live AST-like extraction of outline items, included/linked files, and packages.
   */
};
