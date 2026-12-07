import React from 'react';
import { Database, FileText, FolderOpen } from 'lucide-react';
import { ActionRow, SectionTitle } from './shared';

interface OpenTabProps {
  busy: boolean;
  onOpenProject: () => void;
  onImport: (source: 'file' | 'folder') => void;
}

export const OpenTab: React.FC<OpenTabProps> = ({ busy, onOpenProject, onImport }) => (
  <>
    <SectionTitle title="Mở / Nhập" sub="Nhập sẽ chép tệp vào một dự án .ftproj mới; tệp gốc trên ổ đĩa giữ nguyên." />
    <div className="space-y-2">
      <ActionRow
        icon={<Database size={18} />}
        label="Mở dự án .ftproj…"
        hint="Mở một dự án FastTeX đã có"
        disabled={busy}
        onClick={onOpenProject}
      />
      <ActionRow
        icon={<FileText size={18} />}
        label="Nhập từ tệp .tex…"
        hint="Lấy tệp gốc cùng các tệp nó dùng (\input, \include, .sty, .bib)"
        disabled={busy}
        onClick={() => onImport('file')}
      />
      <ActionRow
        icon={<FolderOpen size={18} />}
        label="Nhập từ thư mục…"
        hint="Lấy mọi tệp LaTeX và hình ảnh trong thư mục"
        disabled={busy}
        onClick={() => onImport('folder')}
      />
    </div>
  </>
);
