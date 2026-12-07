import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { FolderOpen, Package, Plus, X } from 'lucide-react';
import { IpcService } from '../../../services/ipc';
import { confirmAction } from '../../../services/feedback';
import { demoForPackage, type DemoProject } from '../../../data/demoProjects';
import { parsePackage, type CatalogItem } from '../../../data/packageCatalog';
import type { BuiltinPackageItem } from '../../../types';
import { PackageSidebar } from './PackageSidebar';
import { PackageEditorPane, type LibraryTab, type PackageDoc } from './PackageEditorPane';

interface LibraryManagerModalProps {
  onClose: () => void;
  /** Packages the root file loads (`\usepackage` names). */
  activePackages: string[];
  rootFileName: string;
  activeFileName: string;
  onToggleUsepackage: (name: string, enable: boolean) => void;
  onInsertSnippet: (code: string) => void;
  /** Opens the package's guide project. */
  onOpenGuide: (guide: DemoProject) => void;
}

const NAME_RE = /^[A-Za-z][A-Za-z0-9_-]*$/;

const newPackageSource = (name: string) => {
  const d = new Date();
  const date = `${d.getFullYear()}/${String(d.getMonth() + 1).padStart(2, '0')}/${String(d.getDate()).padStart(2, '0')}`;
  return `\\NeedsTeXFormat{LaTeX2e}
\\ProvidesPackage{${name}}[${date} v1.0 Mô tả ngắn về gói]

% ==============================================================================
% 1. MÀU
% ==============================================================================
\\RequirePackage{xcolor}
\\definecolor{${name}Main}{HTML}{4F46E5}

% ==============================================================================
% 2. LỆNH
% ==============================================================================
% Chữ đậm theo màu chính của gói
\\newcommand{\\${name.replace(/[^A-Za-z]/g, '')}Nhan}[1]{\\textcolor{${name}Main}{\\textbf{#1}}}

\\endinput
`;
};

const fold = (s: string) =>
  s
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase();

/** Full-screen manager for .sty packages: browse and insert their commands, or edit their source. */
export const LibraryManagerModal: React.FC<LibraryManagerModalProps> = ({
  onClose,
  activePackages,
  rootFileName,
  activeFileName,
  onToggleUsepackage,
  onInsertSnippet,
  onOpenGuide,
}) => {
  const [packages, setPackages] = useState<BuiltinPackageItem[]>([]);
  const [selected, setSelected] = useState<string | null>('fastcolors.sty');
  const [doc, setDoc] = useState<PackageDoc | null>(null);
  const [newName, setNewName] = useState('');
  const [tab, setTab] = useState<LibraryTab>('commands');
  const [listQuery, setListQuery] = useState('');
  const [cmdQuery, setCmdQuery] = useState('');
  const [status, setStatus] = useState<{ ok: boolean; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const [insertedKey, setInsertedKey] = useState<string | null>(null);
  const insertedTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(() => {
    return () => {
      if (insertedTimerRef.current) clearTimeout(insertedTimerRef.current);
    };
  }, []);

  const creating = doc?.file === null;
  const dirty = !!doc && doc.code !== doc.original;
  const pkg = packages.find((p) => p.fileName === selected);
  const pkgName = creating ? newName.trim() : (pkg?.name ?? selected?.replace(/\.sty$/, '') ?? '');
  const isActive = !creating && activePackages.includes(pkgName);
  const guide = !creating && selected ? demoForPackage(selected) : null;

  const loadDoc = useCallback(async (fileName: string) => {
    try {
      const text = await IpcService.readPackageContent(fileName);
      setDoc({ file: fileName, original: text, code: text });
    } catch (err) {
      setDoc({ file: fileName, original: '', code: '' });
      setStatus({ ok: false, text: String(err) });
    }
  }, []);

  const openPackage = (fileName: string) => {
    setSelected(fileName);
    setCmdQuery('');
    loadDoc(fileName);
  };

  const refresh = useCallback(async () => {
    try {
      setPackages(await IpcService.listBuiltinPackages());
    } catch (err) {
      setStatus({ ok: false, text: `Không đọc được danh sách gói: ${err}` });
    }
  }, []);

  useEffect(() => {
    IpcService.listBuiltinPackages()
      .then(setPackages)
      .catch((err) => setStatus({ ok: false, text: `Không đọc được danh sách gói: ${err}` }));
    IpcService.readPackageContent('fastcolors.sty')
      .then((text) => setDoc({ file: 'fastcolors.sty', original: text, code: text }))
      .catch((err) => setStatus({ ok: false, text: String(err) }));
  }, []);

  const confirmDiscard = useCallback(
    async () =>
      !dirty ||
      confirmAction({
        title: 'Bỏ thay đổi chưa lưu',
        message: 'Mã nguồn có thay đổi chưa lưu. Bỏ các thay đổi này?',
        confirmLabel: 'Bỏ thay đổi',
        danger: true,
      }),
    [dirty]
  );

  const close = useCallback(async () => {
    if (await confirmDiscard()) onClose();
  }, [confirmDiscard, onClose]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') void close();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [close]);

  const select = async (fileName: string) => {
    if (fileName === selected && !creating) return;
    if (!(await confirmDiscard())) return;
    setStatus(null);
    openPackage(fileName);
  };

  const startCreate = async () => {
    if (!(await confirmDiscard())) return;
    setSelected(null);
    setNewName('');
    setDoc({ file: null, original: '', code: newPackageSource('tengoi') });
    setTab('code');
    setStatus(null);
  };

  const save = async () => {
    if (!doc) return;
    const name = pkgName;
    if (!NAME_RE.test(name)) {
      setStatus({ ok: false, text: 'Tên gói chỉ gồm chữ không dấu, số, "_" hoặc "-", bắt đầu bằng chữ.' });
      return;
    }
    if (
      creating &&
      packages.some((p) => p.name === name) &&
      !(await confirmAction({
        title: 'Ghi đè gói đã có',
        message: `Đã có gói ${name}.sty. Ghi đè?`,
        confirmLabel: 'Ghi đè',
        danger: true,
      }))
    ) {
      return;
    }
    const code = creating ? doc.code.replace(/\\ProvidesPackage\{[^}]*\}/, `\\ProvidesPackage{${name}}`) : doc.code;
    setBusy(true);
    try {
      const res = await IpcService.saveBuiltinPackage(`${name}.sty`, code);
      setDoc({ file: `${name}.sty`, original: code, code });
      setSelected(`${name}.sty`);
      setStatus({ ok: true, text: res.message });
      await refresh();
    } catch (err) {
      setStatus({ ok: false, text: String(err) });
    } finally {
      setBusy(false);
    }
  };

  const remove = async () => {
    if (!pkg || pkg.isBuiltin) return;
    if (
      !(await confirmAction({
        title: 'Xoá gói TeX',
        message: `Xoá vĩnh viễn ${pkg.fileName}?`,
        confirmLabel: 'Xoá',
        danger: true,
      }))
    ) {
      return;
    }
    try {
      await IpcService.deleteBuiltinPackage(pkg.fileName);
      if (isActive) onToggleUsepackage(pkg.name, false);
      await refresh();
      setDoc(null);
      openPackage('fastcolors.sty');
      setStatus({ ok: true, text: `Đã xoá ${pkg.fileName}` });
    } catch (err) {
      setStatus({ ok: false, text: String(err) });
    }
  };

  const insert = (item: CatalogItem) => {
    onInsertSnippet(item.insert);
    setInsertedKey(item.key);
    if (insertedTimerRef.current) clearTimeout(insertedTimerRef.current);
    insertedTimerRef.current = setTimeout(() => setInsertedKey((k) => (k === item.key ? null : k)), 1500);
  };

  const summary = useMemo(() => parsePackage(creating ? (doc?.code ?? '') : (doc?.original ?? '')), [creating, doc]);

  const listed = useMemo(() => {
    const q = fold(listQuery.trim());
    const match = packages.filter((p) => !q || fold(`${p.fileName} ${p.description} ${p.packageName ?? ''}`).includes(q));
    const sort = (a: BuiltinPackageItem, b: BuiltinPackageItem) => a.fileName.localeCompare(b.fileName);
    return [
      { title: 'TeX-Compute', items: match.filter((p) => p.group === 'tex-compute').sort(sort) },
      { title: 'TeX-Style', items: match.filter((p) => p.group === 'tex-style' || p.group === 'tex-style-test').sort(sort) },
      { title: 'Đi kèm ứng dụng', items: match.filter((p) => !p.group && p.isBuiltin).sort(sort) },
      { title: 'Gói của bạn', items: match.filter((p) => !p.group && !p.isBuiltin).sort(sort) },
    ].filter((g) => g.items.length > 0);
  }, [packages, listQuery]);

  const description = creating ? 'Gói mới, chưa lưu' : summary.description || pkg?.description || '';

  return (
    <div
      className="fixed inset-0 z-50 flex flex-col bg-surface-modal text-zinc-200 text-xs"
      role="dialog"
      aria-modal="true"
      aria-label="Quản lý gói TeX"
    >
      <header className="h-[52px] shrink-0 px-4 flex items-center gap-3 border-b border-white/[0.08] bg-surface-panel">
        <Package size={16} className="text-indigo-400" />
        <div className="min-w-0">
          <div className="text-sm font-semibold text-zinc-100">Gói TeX</div>
          <div className="text-[10.5px] text-zinc-500 truncate">Các tệp .sty dùng được trong mọi dự án</div>
        </div>
        <div className="flex-1" />
        <button
          onClick={startCreate}
          className="flex items-center gap-1.5 px-3 py-1.5 rounded-md bg-indigo-600 hover:bg-indigo-500 text-white font-semibold"
        >
          <Plus size={13} /> Tạo gói mới
        </button>
        <button
          onClick={() => IpcService.openPackagesDirectory().catch((err) => setStatus({ ok: false, text: String(err) }))}
          title="Mở thư mục ~/.fasttex/packages"
          className="flex items-center gap-1.5 px-3 py-1.5 rounded-md bg-white/[0.06] hover:bg-white/[0.1] border border-white/[0.08] text-zinc-300"
        >
          <FolderOpen size={13} /> Mở thư mục
        </button>
        <button
          onClick={() => void close()}
          title="Đóng (Esc)"
          aria-label="Đóng"
          className="p-1.5 rounded-md text-zinc-400 hover:text-zinc-100 hover:bg-white/[0.08]"
        >
          <X size={16} />
        </button>
      </header>

      <div className="flex-1 flex min-h-0">
        <PackageSidebar
          listQuery={listQuery}
          onListQueryChange={setListQuery}
          creating={creating}
          newName={newName}
          listed={listed}
          selected={selected}
          activePackages={activePackages}
          rootFileName={rootFileName}
          onSelect={select}
        />
        <PackageEditorPane
          creating={creating}
          newName={newName}
          onNewNameChange={setNewName}
          selected={selected}
          description={description}
          summary={summary}
          guide={guide}
          onOpenGuide={async (g) => {
            if (await confirmDiscard()) onOpenGuide(g);
          }}
          pkgName={pkgName}
          isActive={isActive}
          onToggleUsepackage={onToggleUsepackage}
          rootFileName={rootFileName}
          activeFileName={activeFileName}
          tab={tab}
          onTabChange={setTab}
          dirty={dirty}
          status={status}
          cmdQuery={cmdQuery}
          onCmdQueryChange={setCmdQuery}
          insertedKey={insertedKey}
          onInsertCommand={insert}
          pkg={pkg}
          doc={doc}
          onDocChange={setDoc}
          busy={busy}
          onSave={save}
          onRemove={remove}
        />
      </div>
    </div>
  );
};
