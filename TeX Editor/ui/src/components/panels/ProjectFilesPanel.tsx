import React, { useMemo, useState } from 'react';
import { ArrowDown, ArrowUp, Check, FileCode2, FilePlus2, ImagePlus, LayoutTemplate, Pencil, Plus, Trash2, X } from 'lucide-react';
import { includedOrder, slugPath } from '../../services/rootIncludes';
import { COMPONENT_TEMPLATES, type ComponentTemplateId } from '../../data/componentTemplates';
import { confirmAction } from '../../services/feedback';
import { DropdownMenu, MenuItem, MenuLabel, MenuSeparator } from '../ui/DropdownMenu';

interface ProjectFilesPanelProps {
  files: Record<string, string>;
  rootFile: string;
  activeFileName: string;
  onOpen: (path: string) => void;
  /** `title` is the chapter/section heading typed by the user; the file name is derived from it. */
  onCreate: (title: string) => Promise<void>;
  onCreateFromTemplate: (id: ComponentTemplateId) => Promise<void>;
  onAddFiles: () => void;
  onRename: (from: string, to: string) => Promise<void>;
  onDelete: (path: string) => Promise<void>;
  onMove: (path: string, direction: 'up' | 'down') => void;
  onToggleCompile: (path: string, include: boolean) => void;
}

type RowKind = 'root' | 'preamble' | 'included' | 'unused';

const ICON_BTN =
  'p-0.5 rounded text-zinc-500 hover:text-zinc-100 hover:bg-white/[0.08] disabled:opacity-25 disabled:hover:bg-transparent';
const INPUT =
  'flex-1 min-w-0 bg-black/50 border border-indigo-500/60 rounded px-1.5 py-0.5 text-[11px] font-mono text-zinc-100 focus:outline-none';

/** Project mode: the .tex files stored in the project, managed like a file tree. */
export const ProjectFilesPanel: React.FC<ProjectFilesPanelProps> = ({
  files,
  rootFile,
  activeFileName,
  onOpen,
  onCreate,
  onCreateFromTemplate,
  onAddFiles,
  onRename,
  onDelete,
  onMove,
  onToggleCompile,
}) => {
  const [adding, setAdding] = useState(false);
  const [newTitle, setNewTitle] = useState('');
  const [renaming, setRenaming] = useState<string | null>(null);
  const [renameValue, setRenameValue] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const { preamble, included, unused } = useMemo(() => {
    const root = files[rootFile] ?? '';
    const pre = includedOrder(root, files, 'preamble').filter((f) => f !== rootFile);
    const body = includedOrder(root, files, 'body').filter((f) => f !== rootFile && !pre.includes(f));
    const rest = Object.keys(files)
      .filter((f) => f.endsWith('.tex') && f !== rootFile && !pre.includes(f) && !body.includes(f))
      .sort();
    return { preamble: pre, included: body, unused: rest };
  }, [files, rootFile]);

  const total = preamble.length + included.length + unused.length + (files[rootFile] !== undefined ? 1 : 0);

  const act = async (fn: () => Promise<void>) => {
    setBusy(true);
    setError(null);
    try {
      await fn();
    } catch (err) {
      setError(String(err));
    } finally {
      setBusy(false);
    }
  };

  const submitNew = () =>
    act(async () => {
      if (!newTitle.trim()) return;
      await onCreate(newTitle.trim());
      setNewTitle('');
      setAdding(false);
    });

  const submitRename = (from: string) =>
    act(async () => {
      const to = slugPath(renameValue);
      if (!to) throw new Error('Tên tệp không hợp lệ');
      if (to !== from) await onRename(from, to);
      setRenaming(null);
    });

  const row = (path: string, kind: RowKind, idx = 0) => {
    const isActive = path === activeFileName;
    if (renaming === path) {
      return (
        <div key={path} className="flex items-center gap-1 px-1.5 py-1">
          <input
            autoFocus
            value={renameValue}
            onChange={(e) => setRenameValue(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter') submitRename(path);
              if (e.key === 'Escape') setRenaming(null);
            }}
            className={INPUT}
            title="Có thể gõ thư mục, ví dụ chapters/chuong-1.tex"
          />
          <button className={ICON_BTN} onClick={() => submitRename(path)} disabled={busy} title="Lưu tên mới">
            <Check size={12} />
          </button>
          <button className={ICON_BTN} onClick={() => setRenaming(null)} title="Huỷ">
            <X size={12} />
          </button>
        </div>
      );
    }
    const compiled = kind !== 'unused';
    return (
      <div
        key={path}
        className={`group flex items-center gap-1.5 px-1.5 py-1 rounded-md cursor-pointer ${
          isActive ? 'bg-indigo-500/15 text-zinc-100' : 'text-zinc-300 hover:bg-white/[0.04]'
        }`}
        onClick={() => onOpen(path)}
        title={`${path}\nBấm để mở và chỉnh sửa`}
      >
        {kind === 'root' ? (
          <FileCode2 size={12} className="text-indigo-400 shrink-0" />
        ) : (
          <input
            type="checkbox"
            checked={compiled}
            onClick={(e) => e.stopPropagation()}
            onChange={(e) => onToggleCompile(path, e.target.checked)}
            title={compiled ? 'Đang được biên dịch — bỏ chọn để loại khỏi tệp gốc' : 'Chưa được biên dịch — chọn để thêm vào tệp gốc'}
            className="shrink-0 accent-indigo-500"
          />
        )}
        <span className={`font-mono text-[11px] truncate flex-1 ${compiled ? '' : 'text-zinc-500'}`}>{path}</span>
        {kind === 'root' ? (
          <span className="text-[9px] px-1 rounded bg-indigo-500/20 text-indigo-300 font-bold uppercase shrink-0">gốc</span>
        ) : (
          <div className="flex items-center opacity-0 group-hover:opacity-100 shrink-0" onClick={(e) => e.stopPropagation()}>
            {kind === 'included' && (
              <>
                <button className={ICON_BTN} onClick={() => onMove(path, 'up')} disabled={idx === 0} title="Lên trước (thứ tự biên dịch)">
                  <ArrowUp size={11} />
                </button>
                <button
                  className={ICON_BTN}
                  onClick={() => onMove(path, 'down')}
                  disabled={idx === included.length - 1}
                  title="Xuống sau (thứ tự biên dịch)"
                >
                  <ArrowDown size={11} />
                </button>
              </>
            )}
            <button
              className={ICON_BTN}
              onClick={() => {
                setRenaming(path);
                setRenameValue(path);
              }}
              title="Đổi tên / chuyển thư mục"
            >
              <Pencil size={11} />
            </button>
            <button
              className={`${ICON_BTN} hover:!text-rose-300`}
              onClick={() => {
                void confirmAction({
                  title: 'Xoá tệp khỏi dự án',
                  message: `Xoá vĩnh viễn "${path}" khỏi dự án?`,
                  confirmLabel: 'Xoá',
                  danger: true,
                }).then((ok) => {
                  if (ok) act(() => onDelete(path));
                });
              }}
              title="Xoá khỏi dự án"
            >
              <Trash2 size={11} />
            </button>
          </div>
        )}
      </div>
    );
  };

  const groupLabel = (text: string) => (
    <div className="text-[9px] uppercase tracking-wider text-zinc-600 px-1.5 pt-1.5">{text}</div>
  );

  return (
    <section className="border-b border-white/[0.06] px-1.5 pb-2">
      <div className="flex items-center justify-between px-0.5 h-7">
        <span className="text-[9.5px] uppercase tracking-wider font-semibold text-zinc-500">
          Tệp .tex <span className="text-zinc-600 font-mono normal-case">({total})</span>
        </span>
        <DropdownMenu
          align="right"
          widthClass="w-60"
          trigger={({ open, toggle }) => (
            <button
              onClick={toggle}
              className={`flex items-center gap-1 px-1.5 py-0.5 rounded text-[10.5px] font-semibold text-indigo-300 hover:bg-indigo-500/15 ${
                open ? 'bg-indigo-500/15' : ''
              }`}
              title="Thêm tệp vào dự án"
            >
              <Plus size={11} /> Thêm
            </button>
          )}
        >
          {(close) => (
            <>
              <MenuItem
                icon={<FilePlus2 size={12} />}
                label="Tệp mới…"
                hint="Gõ tên chương / mục, tự thêm vào tệp gốc"
                close={close}
                onSelect={() => setAdding(true)}
              />
              <MenuSeparator />
              <MenuLabel>Từ mẫu</MenuLabel>
              {COMPONENT_TEMPLATES.map((t) => (
                <MenuItem
                  key={t.id}
                  icon={<LayoutTemplate size={12} />}
                  label={t.label}
                  hint={t.hint}
                  close={close}
                  onSelect={() => act(() => onCreateFromTemplate(t.id))}
                />
              ))}
              <MenuSeparator />
              <MenuItem
                icon={<ImagePlus size={12} />}
                label="Tệp / hình từ máy…"
                hint="Hình ảnh tự vào thư mục figures/"
                close={close}
                onSelect={onAddFiles}
              />
            </>
          )}
        </DropdownMenu>
      </div>

      {adding && (
        <div className="space-y-0.5 pb-1">
          <div className="flex items-center gap-1">
            <input
              autoFocus
              value={newTitle}
              onChange={(e) => setNewTitle(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter') submitNew();
                if (e.key === 'Escape') setAdding(false);
              }}
              placeholder="Tên chương / mục, vd: Chương 1: Mở đầu"
              className={INPUT}
            />
            <button className={ICON_BTN} onClick={submitNew} disabled={busy || !newTitle.trim()} title="Tạo tệp">
              <Check size={12} />
            </button>
            <button className={ICON_BTN} onClick={() => setAdding(false)} title="Huỷ">
              <X size={12} />
            </button>
          </div>
          {newTitle.trim() && (
            <div className="text-[10px] text-zinc-500 px-0.5 truncate">
              → <span className="font-mono text-zinc-400">{slugPath(newTitle)}</span>, tự thêm vào tệp gốc
            </div>
          )}
        </div>
      )}

      {error && <div className="text-[10px] text-rose-300 px-0.5 break-all">{error}</div>}

      <div className="space-y-0.5">
        {files[rootFile] !== undefined && row(rootFile, 'root')}
        {preamble.length > 0 && groupLabel('Nạp ở phần mở đầu')}
        {preamble.map((p) => row(p, 'preamble'))}
        {preamble.length > 0 && included.length > 0 && groupLabel('Nội dung (theo thứ tự)')}
        {included.map((p, i) => row(p, 'included', i))}
        {unused.length > 0 && groupLabel('Không dùng khi biên dịch')}
        {unused.map((p) => row(p, 'unused'))}
      </div>
    </section>
  );
};
