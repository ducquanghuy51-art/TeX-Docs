import React from 'react';
import { Download, FileCode2, FilePlus2, Image as ImageIcon, Star, Trash2, Upload } from 'lucide-react';
import { FEATURES } from '../../../config/features';
import { engineLabel } from '../../../data/engines';
import type { SessionInfo, TeXEngine } from '../../../types';
import { SectionTitle } from './shared';
import { BTN, fmtSize, INPUT } from './utils';

interface FileRow {
  path: string;
  isBinary: boolean;
  size: number;
}

interface CurrentTabProps {
  session: SessionInfo;
  engine: TeXEngine;
  isProject: boolean;
  busy: boolean;
  targetDir: string;
  onTargetDirChange: (v: string) => void;
  fileRows: FileRow[];
  onAddFiles: () => void;
  onExport: () => void;
  onImportCurrent: () => void;
  onSetRoot: (path: string) => void;
  onRemove: (path: string) => void;
}

export const CurrentTab: React.FC<CurrentTabProps> = ({
  session,
  engine,
  isProject,
  busy,
  targetDir,
  onTargetDirChange,
  fileRows,
  onAddFiles,
  onExport,
  onImportCurrent,
  onSetRoot,
  onRemove,
}) => (
  <>
    <SectionTitle title={session.name} />
    <dl className="grid grid-cols-2 gap-px rounded-lg overflow-hidden border border-white/[0.08] bg-white/[0.06]">
      {[
        ['Vị trí', session.location],
        ['Tệp gốc', session.rootFile],
        ['Số tệp', `${Object.keys(session.files).length} tệp nguồn · ${session.assets.length} hình ảnh / tệp khác`],
        ['Trình biên dịch', engineLabel(session.engine ?? engine)],
      ].map(([k, v]) => (
        <div key={k} className="bg-surface-panel px-3 py-2 min-w-0">
          <dt className="text-[10.5px] text-zinc-500">{k}</dt>
          <dd className="text-[12px] text-zinc-200 font-mono break-all">{v}</dd>
        </div>
      ))}
    </dl>

    <div className="flex flex-wrap items-center gap-2">
      <button className={BTN} onClick={onAddFiles} disabled={busy}>
        <FilePlus2 size={13} /> Thêm tệp…
      </button>
      {isProject && (
        <input
          value={targetDir}
          onChange={(e) => onTargetDirChange(e.target.value)}
          placeholder="vào thư mục con (vd: figures)"
          title="Để trống: thêm vào thư mục gốc của dự án"
          className={`${INPUT} !w-52 !h-7`}
        />
      )}
      <div className="flex-1" />
      {isProject && (
        <button className={BTN} onClick={onExport} disabled={busy} title="Ghi toàn bộ tệp của dự án ra một thư mục trên ổ đĩa">
          <Download size={13} /> Xuất ra thư mục…
        </button>
      )}
      {!isProject && FEATURES.externalMode && (
        <button className={BTN} onClick={onImportCurrent} disabled={busy}>
          <Upload size={13} /> Chuyển thành dự án…
        </button>
      )}
    </div>

    <section className="rounded-lg border border-white/[0.08] overflow-hidden">
      <div className="px-3 py-1.5 bg-white/[0.03] border-b border-white/[0.06] text-[11px] font-medium text-zinc-300">
        Tệp trong dự án
      </div>
      <div className="divide-y divide-white/[0.04]">
        {fileRows.map((f) => {
          const isRoot = f.path === session.rootFile;
          return (
            <div key={f.path} className="group flex items-center gap-2 px-3 py-1.5 hover:bg-white/[0.02]">
              {f.isBinary ? (
                <ImageIcon size={13} className="text-purple-300 shrink-0" />
              ) : (
                <FileCode2 size={13} className="text-emerald-400 shrink-0" />
              )}
              <span className="text-[12px] font-mono text-zinc-200 truncate flex-1" title={f.path}>
                {f.path}
              </span>
              {isRoot && <span className="text-[9.5px] px-1 rounded bg-indigo-500/20 text-indigo-300">Tệp gốc</span>}
              <span className="text-[10.5px] text-zinc-500 w-16 text-right">{fmtSize(f.size)}</span>
              <span className="flex w-12 justify-end opacity-0 group-hover:opacity-100">
                {!f.isBinary && f.path.endsWith('.tex') && !isRoot && (
                  <button
                    onClick={() => onSetRoot(f.path)}
                    disabled={busy}
                    title="Đặt làm tệp gốc để biên dịch"
                    className="p-1 rounded text-zinc-400 hover:text-amber-300 hover:bg-white/[0.06]"
                  >
                    <Star size={12} />
                  </button>
                )}
                {!isRoot && (
                  <button
                    onClick={() => onRemove(f.path)}
                    disabled={busy}
                    title={isProject ? 'Xoá khỏi dự án' : 'Bỏ khỏi danh sách (giữ tệp trên ổ đĩa)'}
                    className="p-1 rounded text-rose-400/80 hover:text-rose-300 hover:bg-rose-500/10"
                  >
                    <Trash2 size={12} />
                  </button>
                )}
              </span>
            </div>
          );
        })}
      </div>
    </section>
  </>
);
