import React, { useEffect, useMemo, useState } from 'react';
import { Clock, Database, FileText, FolderInput, FolderOpen, Loader2, Plus, Search, Sparkles, X } from 'lucide-react';
import { IpcService } from '../../../services/ipc';
import { confirmAction } from '../../../services/feedback';
import { FEATURES } from '../../../config/features';
import { loadDemoFiles, type DemoProject } from '../../../data/demoProjects';
import { buildStarterProject, type StarterKind } from '../../../services/projectStarter';
import type { RecentSession, SessionInfo, TeXEngine } from '../../../types';
import { NavItem, SectionTitle } from './shared';
import {
  baseName,
  BLANK_TEMPLATE,
  BTN,
  BTN_PRIMARY,
  fmtDate,
  fold,
  stem,
  TEMPLATES,
  type WorkspaceSection,
  type WorkspaceTab,
} from './utils';
import { CurrentTab } from './CurrentTab';
import { CreateTab } from './CreateTab';
import { OpenTab } from './OpenTab';
import { DemosTab } from './DemosTab';
import { ExternalTab } from './ExternalTab';

export type { WorkspaceTab };

interface WorkspaceModalProps {
  initialTab: WorkspaceTab;
  onClose: () => void;
  session: SessionInfo | null;
  engine: TeXEngine;
  onBeforeSwitch: () => Promise<void>;
  onSessionChange: (info: SessionInfo) => void;
  onSessionUpdate: (info: SessionInfo) => void;
}

/** Full-screen project manager: current project, create, open / import, recent projects. */
export const WorkspaceModal: React.FC<WorkspaceModalProps> = ({
  initialTab,
  onClose,
  session,
  engine,
  onBeforeSwitch,
  onSessionChange,
  onSessionUpdate,
}) => {
  const hasSession = !!session && (FEATURES.externalMode || session.mode === 'project');
  const [section, setSection] = useState<WorkspaceSection>(() => {
    if (initialTab === 'current') return hasSession ? 'current' : 'create';
    if (initialTab === 'external') return FEATURES.externalMode ? 'external' : 'create';
    return initialTab;
  });
  const [recent, setRecent] = useState<RecentSession[]>([]);
  const [recentQuery, setRecentQuery] = useState('');
  const [selectedRecent, setSelectedRecent] = useState<string | null>(null);
  const [busy, setBusy] = useState<string | null>(null);
  const [message, setMessage] = useState<{ text: string; error?: boolean } | null>(null);
  const [newName, setNewName] = useState('');
  const [templateId, setTemplateId] = useState(BLANK_TEMPLATE.id);
  const [kind, setKind] = useState<StarterKind>('book');
  const [customPath, setCustomPath] = useState<string | null>(null);
  const [suggestedPath, setSuggestedPath] = useState('');
  const [targetDir, setTargetDir] = useState('');

  useEffect(() => {
    IpcService.recentSessions()
      .then(setRecent)
      .catch(() => setRecent([]));
  }, []);

  useEffect(() => {
    const name = newName.trim();
    if (!name) return;
    const timer = setTimeout(() => {
      IpcService.suggestProjectPath(name).then(setSuggestedPath).catch(() => setSuggestedPath(''));
    }, 250);
    return () => clearTimeout(timer);
  }, [newName]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape' && !busy) onClose();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [busy, onClose]);

  const fileRows = useMemo(() => {
    if (!session) return [];
    const texts = Object.keys(session.files).map((path) => ({
      path,
      isBinary: false,
      size: new TextEncoder().encode(session.files[path]).length,
    }));
    return [...texts, ...session.assets].sort((a, b) => a.path.localeCompare(b.path));
  }, [session]);

  const recentShown = useMemo(() => {
    const q = fold(recentQuery.trim());
    return recent
      .filter((r) => FEATURES.externalMode || r.kind === 'project')
      .filter((r) => !q || fold(`${r.name} ${r.path}`).includes(q));
  }, [recent, recentQuery]);

  const isProject = session?.mode === 'project';
  const recentEntry = recent.find((r) => r.path === selectedRecent) ?? null;
  const template = TEMPLATES.find((t) => t.id === templateId) ?? BLANK_TEMPLATE;
  const usesTemplate = template.id !== BLANK_TEMPLATE.id;

  const run = async (label: string, fn: () => Promise<void>) => {
    setBusy(label);
    setMessage(null);
    try {
      await fn();
    } catch (err) {
      setMessage({ text: String(err), error: true });
    } finally {
      setBusy(null);
    }
  };

  const switchTo = async (open: () => Promise<SessionInfo>) => {
    await onBeforeSwitch();
    onSessionChange(await open());
    onClose();
  };

  const handleOpenTex = () =>
    run('Đang mở tệp…', async () => {
      const path = await IpcService.chooseTexFile();
      if (path) await switchTo(() => IpcService.openExternalFile(path));
    });

  const handleOpenFolder = () =>
    run('Đang mở thư mục…', async () => {
      const dir = await IpcService.chooseProjectDirectory();
      if (dir) await switchTo(() => IpcService.openExternalFolder(dir));
    });

  const handleOpenProject = () =>
    run('Đang mở dự án…', async () => {
      const path = await IpcService.chooseProjectFile();
      if (path) await switchTo(() => IpcService.openProjectFile(path));
    });

  const handleCreateProject = () =>
    run('Đang tạo dự án…', async () => {
      const name = newName.trim();
      if (!name) throw new Error('Hãy nhập tên dự án');
      const path = customPath ?? (await IpcService.suggestProjectPath(name));
      const files = template.files ?? buildStarterProject(name, kind);
      await switchTo(() => IpcService.createProject(path, name, template.engine ?? engine, files, 'main.tex'));
    });

  const handleCreateDemo = (demo: DemoProject) =>
    run(`Đang tạo ${demo.name}…`, async () => {
      const files = await loadDemoFiles(demo);
      const path = await IpcService.suggestProjectPath(demo.name);
      await switchTo(() => IpcService.createProject(path, demo.name, demo.engine, files, demo.root));
    });

  const handlePickLocation = () =>
    run('Chọn nơi lưu…', async () => {
      const path = await IpcService.chooseNewProjectPath(newName.trim() || 'du_an');
      if (path) setCustomPath(path);
    });

  const handleImport = (source: 'file' | 'folder' | 'current') =>
    run('Đang nhập vào dự án…', async () => {
      const src =
        source === 'current'
          ? (session?.location ?? null)
          : source === 'file'
            ? await IpcService.chooseTexFile()
            : await IpcService.chooseProjectDirectory();
      if (!src) return;
      const name = source === 'folder' ? baseName(src) : stem(src);
      const dest = await IpcService.chooseNewProjectPath(name);
      if (!dest) return;
      await onBeforeSwitch();
      const { session: info, report } = await IpcService.importToProject(src, dest, name, engine);
      onSessionChange(info);
      setSection('current');
      setMessage({
        text:
          `Đã nhập ${report.count} tệp vào ${baseName(report.path)}` +
          (report.skipped.length ? `. Bỏ qua (nằm ngoài thư mục gốc): ${report.skipped.map(baseName).join(', ')}` : ''),
      });
    });

  const handleExport = () =>
    run('Đang xuất dự án…', async () => {
      const dir = await IpcService.chooseProjectDirectory();
      if (!dir) return;
      await onBeforeSwitch();
      let report;
      try {
        report = await IpcService.exportProject(dir, false);
      } catch (err) {
        const text = String(err);
        if (!text.includes('EXISTS:')) throw err;
        const clashes = text.slice(text.indexOf('EXISTS:') + 7);
        const ok = await confirmAction({
          title: 'Ghi đè tệp đã tồn tại',
          message: `Thư mục đã có các tệp:\n${clashes}\n\nGhi đè?`,
          confirmLabel: 'Ghi đè',
          danger: true,
        });
        if (!ok) return;
        report = await IpcService.exportProject(dir, true);
      }
      setMessage({ text: `Đã xuất ${report.count} tệp. Tệp gốc: ${report.path}` });
    });

  const handleAddFiles = () =>
    run('Đang thêm tệp…', async () => {
      const paths = await IpcService.chooseFiles();
      if (paths.length === 0) return;
      await onBeforeSwitch();
      const { session: info, report } = await IpcService.addFiles(paths, isProject ? targetDir : undefined);
      onSessionUpdate(info);
      setMessage({
        text:
          `Đã thêm ${report.count} tệp` +
          (report.skipped.length ? `. Không thêm (không phải tệp văn bản LaTeX): ${report.skipped.map(baseName).join(', ')}` : ''),
      });
    });

  const handleRemove = (path: string) =>
    run('Đang gỡ tệp…', async () => {
      const question = isProject
        ? `Xoá vĩnh viễn "${path}" khỏi dự án?`
        : `Bỏ "${path}" khỏi danh sách đang mở? (Tệp trên ổ đĩa giữ nguyên)`;
      const ok = await confirmAction({
        title: isProject ? 'Xoá tệp khỏi dự án' : 'Gỡ tệp khỏi phiên làm việc',
        message: question,
        confirmLabel: isProject ? 'Xoá' : 'Bỏ',
        danger: isProject,
      });
      if (!ok) return;
      onSessionUpdate(await IpcService.removeFile(path));
    });

  const handleSetRoot = (path: string) =>
    run('Đang đặt tệp gốc…', async () => {
      onSessionUpdate(await IpcService.setRootFile(path));
      setMessage({ text: `Tệp gốc để biên dịch: ${path}` });
    });

  const handleOpenRecent = (entry: RecentSession) => run('Đang mở…', () => switchTo(() => IpcService.openRecent(entry)));

  const go = (s: WorkspaceSection) => {
    setSection(s);
    setMessage(null);
  };

  const isCurrentRecent = (r: RecentSession) => !!session && session.location.toLowerCase() === r.path.toLowerCase();

  return (
    <div
      className="fixed inset-0 z-50 flex flex-col bg-surface-modal text-zinc-200 text-xs"
      role="dialog"
      aria-modal="true"
      aria-label="Quản lý dự án"
    >
      <header className="h-[52px] shrink-0 px-4 flex items-center gap-3 border-b border-white/[0.08] bg-surface-panel">
        <Database size={16} className="text-sky-400" />
        <div className="min-w-0">
          <div className="text-sm font-semibold text-zinc-100">Quản lý dự án</div>
          <div className="text-[10.5px] text-zinc-500 truncate">
            {hasSession ? `Đang mở: ${session?.name}` : 'Mỗi dự án là một tệp .ftproj chứa toàn bộ nguồn và hình ảnh'}
          </div>
        </div>
        <div className="flex-1" />
        <button
          onClick={onClose}
          disabled={!!busy}
          title="Đóng (Esc)"
          aria-label="Đóng"
          className="p-1.5 rounded-md text-zinc-400 hover:text-zinc-100 hover:bg-white/[0.08]"
        >
          <X size={16} />
        </button>
      </header>

      {(busy || message) && (
        <div
          className={`shrink-0 px-4 py-1.5 text-[11px] border-b flex items-center gap-2 ${
            message?.error ? 'bg-rose-950/40 text-rose-300 border-rose-500/20' : 'bg-indigo-950/30 text-indigo-200 border-indigo-500/20'
          }`}
        >
          {busy && <Loader2 size={12} className="animate-spin" />}
          <span className="break-all">{busy ?? message?.text}</span>
        </div>
      )}

      <div className="flex-1 flex min-h-0">
        <aside className="w-[280px] shrink-0 flex flex-col border-r border-white/[0.08] bg-surface-panel">
          <nav className="p-2 space-y-0.5 border-b border-white/[0.06]">
            {hasSession && (
              <NavItem
                active={section === 'current'}
                icon={<Database size={14} />}
                label="Đang mở"
                hint={session?.name}
                onClick={() => go('current')}
              />
            )}
            <NavItem active={section === 'create'} icon={<Plus size={14} />} label="Tạo dự án mới" onClick={() => go('create')} />
            <NavItem
              active={section === 'open'}
              icon={<FolderInput size={14} />}
              label="Mở / Nhập"
              hint="Tệp .ftproj, tệp .tex hoặc thư mục"
              onClick={() => go('open')}
            />
            <NavItem
              active={section === 'demos'}
              icon={<Sparkles size={14} />}
              label="Dự án mẫu"
              hint="Mỗi phong cách một tài liệu hoàn chỉnh"
              onClick={() => go('demos')}
            />
            {FEATURES.externalMode && (
              <NavItem
                active={section === 'external'}
                icon={<FileText size={14} />}
                label="Tệp ngoài"
                hint="Sửa tệp .tex ngay trên ổ đĩa"
                onClick={() => go('external')}
              />
            )}
          </nav>

          <div className="px-3 pt-3 pb-1.5 flex items-center gap-1.5 text-[10.5px] font-semibold uppercase tracking-wide text-zinc-500">
            <Clock size={11} /> Gần đây
          </div>
          <div className="px-2 pb-2">
            <div className="relative">
              <Search size={12} className="absolute left-2.5 top-2 text-zinc-500" />
              <input
                value={recentQuery}
                onChange={(e) => setRecentQuery(e.target.value)}
                placeholder="Tìm dự án…"
                className="w-full h-7 pl-7 pr-2 rounded-md bg-black/40 border border-white/[0.1] placeholder:text-zinc-600 focus:outline-none focus:border-indigo-500/60"
              />
            </div>
          </div>
          <div className="flex-1 overflow-y-auto px-2 pb-2 space-y-0.5">
            {recentShown.length === 0 && (
              <p className="px-2 py-1 text-[11px] text-zinc-500">{recentQuery ? 'Không tìm thấy.' : 'Chưa có dự án nào.'}</p>
            )}
            {recentShown.map((r) => (
              <button
                key={r.path}
                onClick={() => {
                  setSelectedRecent(r.path);
                  go('recent');
                }}
                onDoubleClick={() => handleOpenRecent(r)}
                title={`${r.path}\nNháy đúp để mở`}
                className={`w-full flex items-center gap-2 px-2 py-1.5 rounded-md text-left ${
                  section === 'recent' && selectedRecent === r.path ? 'bg-white/[0.08] text-zinc-100' : 'text-zinc-300 hover:bg-white/[0.04]'
                }`}
              >
                {r.kind === 'project' ? (
                  <Database size={12} className="text-sky-400 shrink-0" />
                ) : (
                  <FileText size={12} className="text-amber-400 shrink-0" />
                )}
                <span className="flex-1 min-w-0 truncate">{r.name}</span>
                {isCurrentRecent(r) && <span className="text-[9.5px] px-1 rounded bg-emerald-500/15 text-emerald-300 shrink-0">Đang mở</span>}
              </button>
            ))}
          </div>
        </aside>

        <main className="flex-1 min-w-0 overflow-y-auto">
          <div className="max-w-3xl mx-auto p-6 space-y-5">
            {section === 'current' && session && (
              <CurrentTab
                session={session}
                engine={engine}
                isProject={isProject}
                busy={!!busy}
                targetDir={targetDir}
                onTargetDirChange={setTargetDir}
                fileRows={fileRows}
                onAddFiles={handleAddFiles}
                onExport={handleExport}
                onImportCurrent={() => handleImport('current')}
                onSetRoot={handleSetRoot}
                onRemove={handleRemove}
              />
            )}

            {section === 'create' && (
              <CreateTab
                newName={newName}
                onNewNameChange={setNewName}
                kind={kind}
                onKindChange={setKind}
                templateId={templateId}
                onTemplateIdChange={setTemplateId}
                usesTemplate={usesTemplate}
                customPath={customPath}
                suggestedPath={suggestedPath}
                busy={!!busy}
                onPickLocation={handlePickLocation}
                onCreateProject={handleCreateProject}
              />
            )}

            {section === 'open' && <OpenTab busy={!!busy} onOpenProject={handleOpenProject} onImport={handleImport} />}

            {section === 'demos' && <DemosTab busy={!!busy} onCreateDemo={handleCreateDemo} />}

            {FEATURES.externalMode && section === 'external' && (
              <ExternalTab busy={!!busy} onOpenTex={handleOpenTex} onOpenFolder={handleOpenFolder} />
            )}

            {section === 'recent' &&
              (recentEntry ? (
                <>
                  <SectionTitle title={recentEntry.name} />
                  <dl className="grid grid-cols-1 gap-px rounded-lg overflow-hidden border border-white/[0.08] bg-white/[0.06]">
                    {[
                      ['Vị trí', recentEntry.path],
                      ['Mở lần cuối', fmtDate(recentEntry.openedAt)],
                    ].map(([k, v]) => (
                      <div key={k} className="bg-surface-panel px-3 py-2 min-w-0">
                        <dt className="text-[10.5px] text-zinc-500">{k}</dt>
                        <dd className="text-[12px] text-zinc-200 font-mono break-all">{v}</dd>
                      </div>
                    ))}
                  </dl>
                  {isCurrentRecent(recentEntry) ? (
                    <div className="flex items-center gap-2">
                      <span className="text-[11px] text-emerald-300">Dự án này đang mở.</span>
                      <button className={BTN} onClick={() => go('current')}>
                        Xem tệp
                      </button>
                    </div>
                  ) : (
                    <button className={BTN_PRIMARY} onClick={() => handleOpenRecent(recentEntry)} disabled={!!busy}>
                      <FolderOpen size={14} /> Mở dự án
                    </button>
                  )}
                </>
              ) : (
                <p className="text-zinc-500">Chọn một dự án ở danh sách bên trái.</p>
              ))}
          </div>
        </main>
      </div>
    </div>
  );
};
