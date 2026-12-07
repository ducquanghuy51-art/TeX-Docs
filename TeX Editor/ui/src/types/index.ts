export type TeXEngine = 'pdflatex' | 'xelatex' | 'lualatex' | 'latexmk';

export type CompilationScope = 'full' | 'focus';

export type DiagnosticSeverity = 'error' | 'warning' | 'info';

export type DiagnosticCategory =
  | 'syntax_error'
  | 'undefined_reference'
  | 'undefined_citation'
  | 'missing_package'
  | 'box_warning'
  | 'font_warning'
  | 'rerun_notice'
  | 'generic';

export interface LatexDiagnostic {
  id: string;
  file?: string;
  line?: number;
  column?: number;
  severity: DiagnosticSeverity;
  category: DiagnosticCategory;
  message: string;
  contextSnippet?: string;
  help?: string;
}

export interface SyncPoint {
  page: number;
  x: number;
  y: number;
  width: number;
  height: number;
}

export interface SourceLocation {
  file: string;
  line: number;
  column?: number;
}

export interface ActiveFocusBlock {
  kind: 'environment' | 'section' | 'paragraph' | 'fallback_full';
  startLine: number;
  endLine: number;
  content: string;
  label?: string;
}

export type OutlineItemKind =
  | 'part'
  | 'chapter'
  | 'section'
  | 'subsection'
  | 'subsubsection'
  | 'file'
  | 'problem'
  | 'tikz'
  | 'table'
  | 'box';

export interface DocumentOutlineItem {
  id: string;
  title: string;
  line: number;
  level: number;
  kind: OutlineItemKind;
  fileName?: string;
  command?: string;
}

export interface IncludedFileInfo {
  id: string;
  fileName: string;
  rawTarget: string;
  command: 'include' | 'input' | 'subfile' | 'import';
  line: number;
  chapterTitle?: string;
  isLoaded: boolean;
  itemCount: number;
}

export interface PackageInfo {
  name: string;
  line: number;
  isCustom?: boolean;
}

export interface BuiltinPackageItem {
  name: string;
  fileName: string;
  path: string;
  isBuiltin: boolean;
  description: string;
  group?: string;
  packageName?: string;
}

export interface TelemetryData {
  engine: TeXEngine;
  fmtHit: boolean;
  passes: number;
  buildTimeMs: number;
  auxChanged: boolean;
  pageCount: number;
  timestamp: string;
}

export interface CompileResult {
  success: boolean;
  pdfPath?: string;
  pdfBase64?: string;
  durationMs: number;
  passes: number;
  usedFmt: boolean;
  diagnostics: LatexDiagnostic[];
  needsRerun: boolean;
  pageCount?: number;
  activeBlock?: ActiveFocusBlock;
}

/** `external`: .tex files on disk (TeXstudio-like). `project`: everything inside one .ftproj file. */
export type SessionMode = 'external' | 'project';

export interface ProjectFileEntry {
  path: string;
  isBinary: boolean;
  size: number;
}

export interface SessionInfo {
  mode: SessionMode;
  name: string;
  /** Root .tex path (external) or .ftproj path (project). */
  location: string;
  workDir: string;
  rootFile: string;
  engine?: string | null;
  files: Record<string, string>;
  /** Binary files stored in the project (empty in external mode). */
  assets: ProjectFileEntry[];
}

export interface RecentSession {
  kind: SessionMode;
  path: string;
  name: string;
  openedAt: number;
}

export interface TransferReport {
  count: number;
  skipped: string[];
  path: string;
}

export interface SessionWithReport {
  session: SessionInfo;
  report: TransferReport;
}

