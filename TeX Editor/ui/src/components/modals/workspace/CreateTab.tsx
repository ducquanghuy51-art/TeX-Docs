import React from 'react';
import { FolderOpen, Plus } from 'lucide-react';
import { engineLabel } from '../../../data/engines';
import { STARTER_KINDS, type StarterKind } from '../../../services/projectStarter';
import { KindIcon, SectionTitle } from './shared';
import { BLANK_TEMPLATE, BTN, BTN_PRIMARY, INPUT, KIND_HINT, TEMPLATE_GROUPS } from './utils';

interface CreateTabProps {
  newName: string;
  onNewNameChange: (v: string) => void;
  kind: StarterKind;
  onKindChange: (k: StarterKind) => void;
  templateId: string;
  onTemplateIdChange: (id: string) => void;
  usesTemplate: boolean;
  customPath: string | null;
  suggestedPath: string;
  busy: boolean;
  onPickLocation: () => void;
  onCreateProject: () => void;
}

export const CreateTab: React.FC<CreateTabProps> = ({
  newName,
  onNewNameChange,
  kind,
  onKindChange,
  templateId,
  onTemplateIdChange,
  usesTemplate,
  customPath,
  suggestedPath,
  busy,
  onPickLocation,
  onCreateProject,
}) => (
  <>
    <SectionTitle title="Tạo dự án mới" sub="Bắt đầu với main.tex; chương, hình ảnh và phong cách thêm sau từ thanh bên." />

    <label className="block space-y-1.5">
      <span className="text-[11px] font-medium text-zinc-400">Tên dự án</span>
      <input
        autoFocus
        value={newName}
        onChange={(e) => onNewNameChange(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === 'Enter' && newName.trim() && !busy) onCreateProject();
        }}
        placeholder="Ví dụ: Tuyển tập Olympic 2026"
        className={`${INPUT} !h-9 !text-[13px]`}
      />
    </label>

    <div className="space-y-1.5">
      <span className="text-[11px] font-medium text-zinc-400">Loại tài liệu</span>
      <div className="grid grid-cols-3 gap-2">
        {STARTER_KINDS.map((k) => {
          const active = kind === k.id && !usesTemplate;
          return (
            <button
              key={k.id}
              type="button"
              onClick={() => {
                onKindChange(k.id);
                onTemplateIdChange(BLANK_TEMPLATE.id);
              }}
              className={`flex items-start gap-2.5 p-3 rounded-lg border text-left transition-colors ${
                active
                  ? 'bg-indigo-500/15 border-indigo-500/70 text-indigo-100'
                  : 'bg-white/[0.02] border-white/[0.08] text-zinc-300 hover:border-white/[0.18]'
              } ${usesTemplate ? 'opacity-50' : ''}`}
            >
              <span className={active ? 'text-indigo-300' : 'text-zinc-500'}>
                <KindIcon kind={k.id} />
              </span>
              <span className="min-w-0">
                <span className="block text-[12.5px] font-semibold">{k.label}</span>
                <span className="block text-[10.5px] text-zinc-500">{KIND_HINT[k.id]}</span>
              </span>
            </button>
          );
        })}
      </div>
    </div>

    <label className="block space-y-1.5">
      <span className="text-[11px] font-medium text-zinc-400">Mẫu phong cách (tuỳ chọn — thay cho loại tài liệu)</span>
      <select value={templateId} onChange={(e) => onTemplateIdChange(e.target.value)} className={INPUT}>
        <option value={BLANK_TEMPLATE.id}>{BLANK_TEMPLATE.label}</option>
        {TEMPLATE_GROUPS.map((g) => (
          <optgroup key={g.name} label={g.name}>
            {g.items.map((t) => (
              <option key={t.id} value={t.id}>
                {t.label}
                {t.engine ? ` (${engineLabel(t.engine)})` : ''}
              </option>
            ))}
          </optgroup>
        ))}
      </select>
    </label>

    <div className="space-y-1.5">
      <span className="text-[11px] font-medium text-zinc-400">Lưu tại</span>
      <div className="flex items-center gap-2">
        <div
          className="flex-1 min-w-0 h-8 px-2.5 flex items-center rounded-md border border-white/[0.08] bg-white/[0.02] font-mono text-[11.5px] text-zinc-300"
          title={customPath ?? suggestedPath}
        >
          <span className="truncate">{customPath ?? (newName.trim() && suggestedPath ? suggestedPath : '~/.fasttex/projects/…')}</span>
        </div>
        <button className={BTN} onClick={onPickLocation} disabled={busy}>
          <FolderOpen size={13} /> Đổi…
        </button>
      </div>
    </div>

    <div className="pt-1">
      <button className={BTN_PRIMARY} onClick={onCreateProject} disabled={busy || !newName.trim()}>
        <Plus size={14} /> Tạo dự án
      </button>
    </div>
  </>
);
