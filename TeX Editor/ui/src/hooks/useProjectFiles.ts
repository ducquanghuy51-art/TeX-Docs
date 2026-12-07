import { useCallback, type Dispatch, type SetStateAction } from 'react';
import { COMPONENT_TEMPLATES, nextComponentPath, type ComponentTemplateId } from '../data/componentTemplates';
import { styleLineRegex, styleUsepackageLine } from '../data/styleLine';
import { notify } from '../services/feedback';
import { IpcService } from '../services/ipc';
import {
  addInclude,
  addPreambleInput,
  moveInclude,
  removeInclude,
  renameInclude,
  rootHasChapters,
  slugPath,
  starterContent,
} from '../services/rootIncludes';
import type { CompilationScope, SessionInfo, TeXEngine } from '../types';
import type { DocumentStyleOption } from '../types/theme';

interface UseProjectFilesOptions {
  files: Record<string, string>;
  setFiles: Dispatch<SetStateAction<Record<string, string>>>;
  setOpenTabs: Dispatch<SetStateAction<string[]>>;
  activeFileName: string;
  setActiveFileName: Dispatch<SetStateAction<string>>;
  rootFileName: string;
  cursorLine: number;
  setSession: Dispatch<SetStateAction<SessionInfo | null>>;
  flushFiles: () => Promise<void>;
  handleSessionUpdate: (info: SessionInfo) => void;
  engine: TeXEngine;
  setEngine: Dispatch<SetStateAction<TeXEngine>>;
  handleCompile: (targetScope?: CompilationScope, overrideEngine?: TeXEngine) => Promise<void>;
  onCloseStyleModal: () => void;
}

export function useProjectFiles({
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
  engine,
  setEngine,
  handleCompile,
  onCloseStyleModal,
}: UseProjectFilesOptions) {
  const updateSourceCode = useCallback(
    (newContent: string) => {
      setFiles((prev) => ({
        ...prev,
        [activeFileName]: newContent,
      }));
    },
    [setFiles, activeFileName]
  );

  /** Writes a new root text into editor state and the project at once. */
  const commitRoot = useCallback(
    async (newRoot: string) => {
      if (newRoot === files[rootFileName]) return;
      setFiles((prev) => ({ ...prev, [rootFileName]: newRoot }));
      await IpcService.saveFile(rootFileName, newRoot);
    },
    [files, rootFileName, setFiles]
  );

  const handleProjectCreateFile = useCallback(
    async (title: string) => {
      let path = slugPath(title);
      if (!path) throw new Error('Tên không hợp lệ');
      const base = path.replace(/\.tex$/, '');
      for (let i = 2; files[path] !== undefined; i++) path = `${base}-${i}.tex`;
      const root = files[rootFileName] ?? '';
      const heading = title.split('/').pop()?.trim() || title;
      const content = starterContent(heading, rootHasChapters(root));
      await IpcService.saveFile(path, content);
      setFiles((prev) => ({ ...prev, [path]: content }));
      await commitRoot(addInclude(root, path));
      setOpenTabs((prev) => (prev.includes(path) ? prev : [...prev, path]));
      setActiveFileName(path);
    },
    [files, rootFileName, commitRoot, setFiles, setOpenTabs, setActiveFileName]
  );

  const handleProjectRenameFile = useCallback(
    async (from: string, to: string) => {
      if (files[to] !== undefined) throw new Error(`Đã có tệp ${to}`);
      await IpcService.saveFile(from, files[from] ?? '');
      const info = await IpcService.renameFile(from, to);
      const isRoot = from === rootFileName;
      const newRoot = isRoot ? null : renameInclude(files[rootFileName] ?? '', from, to);
      if (newRoot !== null && newRoot !== files[rootFileName]) await IpcService.saveFile(rootFileName, newRoot);
      setFiles((prev) => {
        const next = { ...prev, [to]: prev[from] };
        delete next[from];
        if (newRoot !== null) next[rootFileName] = newRoot;
        return next;
      });
      setOpenTabs((prev) => prev.map((t) => (t === from ? to : t)));
      setActiveFileName((prev) => (prev === from ? to : prev));
      setSession(info);
    },
    [files, rootFileName, setFiles, setOpenTabs, setActiveFileName, setSession]
  );

  const handleProjectDeleteFile = useCallback(
    async (path: string) => {
      if (path === rootFileName) throw new Error('Không xoá được tệp gốc');
      await commitRoot(removeInclude(files[rootFileName] ?? '', path));
      const info = await IpcService.removeFile(path);
      setFiles((prev) => {
        const next = { ...prev };
        delete next[path];
        return next;
      });
      setOpenTabs((prev) => prev.filter((t) => t !== path));
      setActiveFileName((prev) => (prev === path ? rootFileName : prev));
      setSession(info);
    },
    [files, rootFileName, commitRoot, setFiles, setOpenTabs, setActiveFileName, setSession]
  );

  const handleProjectMoveFile = useCallback(
    (path: string, direction: 'up' | 'down') => {
      commitRoot(moveInclude(files[rootFileName] ?? '', files, path, direction)).catch((err) =>
        console.error('Could not reorder:', err)
      );
    },
    [files, rootFileName, commitRoot]
  );

  const handleProjectToggleCompile = useCallback(
    (path: string, include: boolean) => {
      const root = files[rootFileName] ?? '';
      commitRoot(include ? addInclude(root, path) : removeInclude(root, path)).catch((err) =>
        console.error('Could not update root includes:', err)
      );
    },
    [files, rootFileName, commitRoot]
  );

  /** "+ Thêm › Từ mẫu": a ready-made chapter / section / figure / macros file, wired into the root. */
  const handleProjectCreateFromTemplate = useCallback(
    async (id: ComponentTemplateId) => {
      const template = COMPONENT_TEMPLATES.find((t) => t.id === id);
      if (!template) return;
      const root = files[rootFileName] ?? '';
      const { path, n } = nextComponentPath(template, files);
      let content = template.content(n);
      if (!rootHasChapters(root)) {
        content = content.replace(/\\section\{/g, '\\subsection{').replace(/\\chapter\{/g, '\\section{');
      }
      await IpcService.saveFile(path, content);
      setFiles((prev) => ({ ...prev, [path]: content }));
      await commitRoot(template.placement === 'preamble' ? addPreambleInput(root, path) : addInclude(root, path));
      setOpenTabs((prev) => (prev.includes(path) ? prev : [...prev, path]));
      setActiveFileName(path);
    },
    [files, rootFileName, commitRoot, setFiles, setOpenTabs, setActiveFileName]
  );

  /** Sidebar "Tệp & hình": images go to figures/ (matches \graphicspath), other files to the root. */
  const handleQuickAddFiles = useCallback(async () => {
    try {
      const paths = await IpcService.chooseFiles();
      if (paths.length === 0) return;
      await flushFiles();
      const isImage = (p: string) => /\.(png|jpe?g|pdf|eps|svg)$/i.test(p);
      const images = paths.filter(isImage);
      const others = paths.filter((p) => !isImage(p));
      let info: SessionInfo | null = null;
      if (images.length) info = (await IpcService.addFiles(images, 'figures')).session;
      if (others.length) info = (await IpcService.addFiles(others)).session;
      if (info) handleSessionUpdate(info);
    } catch (err) {
      notify(`Không thêm được tệp: ${err}`, 'error');
    }
  }, [flushFiles, handleSessionUpdate]);

  // Toggle package in master document (enable/disable)
  const handleToggleUsepackage = useCallback(
    (pkgName: string, enable: boolean) => {
      setFiles((prev) => {
        const docContent = prev[rootFileName] || '';
        const regex = new RegExp(`\\\\usepackage(?:\\[[^\\]]*\\])?\\{${pkgName}\\}\\n?`, 'g');
        if (enable) {
          if (regex.test(docContent)) return prev;
          let newDoc = docContent;
          if (newDoc.includes('\\begin{document}')) {
            newDoc = newDoc.replace('\\begin{document}', `\\usepackage{${pkgName}}\n\n\\begin{document}`);
          } else {
            newDoc = `\\usepackage{${pkgName}}\n` + newDoc;
          }
          return { ...prev, [rootFileName]: newDoc };
        } else {
          const newDoc = docContent.replace(regex, '');
          return { ...prev, [rootFileName]: newDoc };
        }
      });
    },
    [rootFileName, setFiles]
  );

  const handleSelectFile = useCallback(
    (fName: string) => {
      setOpenTabs((prev) => (prev.includes(fName) ? prev : [...prev, fName]));
      setActiveFileName(fName);
    },
    [setOpenTabs, setActiveFileName]
  );

  const handleCloseTab = useCallback(
    (fName: string) => {
      if (fName === rootFileName) return;
      setOpenTabs((prev) => {
        const next = prev.filter((t) => t !== fName);
        if (activeFileName === fName) {
          setActiveFileName(next[next.length - 1] || rootFileName);
        }
        return next;
      });
    },
    [activeFileName, rootFileName, setOpenTabs, setActiveFileName]
  );

  const handleCloseOtherTabs = useCallback(
    (keepFileName: string) => {
      setOpenTabs([rootFileName, ...(keepFileName !== rootFileName ? [keepFileName] : [])]);
      setActiveFileName(keepFileName);
    },
    [rootFileName, setOpenTabs, setActiveFileName]
  );

  const handleInsertSnippet = useCallback(
    (snippet: string) => {
      setFiles((prev) => {
        const cur = prev[activeFileName] || '';
        const lines = cur.split('\n');
        const insertIdx = Math.max(0, cursorLine - 1);
        lines.splice(insertIdx, 0, snippet.replace(/\n$/, ''));
        return {
          ...prev,
          [activeFileName]: lines.join('\n'),
        };
      });
    },
    [activeFileName, cursorLine, setFiles]
  );

  const handleApplyStyle = useCallback(
    (style: DocumentStyleOption) => {
      const rootName = rootFileName;
      const master = files[rootName] || '';
      const targetEngine = style.requiredEngine || engine;
      if (style.requiredEngine && style.requiredEngine !== engine) {
        setEngine(style.requiredEngine);
      }

      const pkgLine = styleUsepackageLine(style);
      const existing = styleLineRegex(style, 'g');
      const support = style.customPackageName ? '' : '\\usepackage{fastcolors}\n\\usepackage{fasttypography}\n';
      let updatedMaster: string;
      if (existing.test(master)) {
        updatedMaster = master.replace(styleLineRegex(style, 'g'), pkgLine);
      } else if (master.includes('\\begin{document}')) {
        updatedMaster = master.replace('\\begin{document}', `${support}${pkgLine}\n\n\\begin{document}`);
      } else {
        updatedMaster = `${support}${pkgLine}\n${master}`;
      }

      setFiles((prev) => ({
        ...prev,
        [rootName]: updatedMaster,
      }));
      onCloseStyleModal();
      setTimeout(() => {
        handleCompile('full', targetEngine);
      }, 150);
    },
    [files, rootFileName, engine, setEngine, setFiles, handleCompile, onCloseStyleModal]
  );

  return {
    updateSourceCode,
    handleProjectCreateFile,
    handleProjectRenameFile,
    handleProjectDeleteFile,
    handleProjectMoveFile,
    handleProjectToggleCompile,
    handleProjectCreateFromTemplate,
    handleQuickAddFiles,
    handleToggleUsepackage,
    handleSelectFile,
    handleCloseTab,
    handleCloseOtherTabs,
    handleInsertSnippet,
    handleApplyStyle,
  };
}
