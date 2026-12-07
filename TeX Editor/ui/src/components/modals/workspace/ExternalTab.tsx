import React from 'react';
import { FileText, FolderOpen } from 'lucide-react';
import { ActionRow, SectionTitle } from './shared';

interface ExternalTabProps {
  busy: boolean;
  onOpenTex: () => void;
  onOpenFolder: () => void;
}

export const ExternalTab: React.FC<ExternalTabProps> = ({ busy, onOpenTex, onOpenFolder }) => (
  <>
    <SectionTitle title="Tệp ngoài" sub="Sửa tệp .tex ngay trên ổ đĩa; mọi chỉnh sửa lưu thẳng vào tệp." />
    <div className="space-y-2">
      <ActionRow
        icon={<FileText size={18} />}
        label="Mở tệp .tex…"
        hint="Tự nạp các tệp nó dùng (\input, \include, .sty, .bib)"
        disabled={busy}
        onClick={onOpenTex}
      />
      <ActionRow
        icon={<FolderOpen size={18} />}
        label="Mở cả thư mục…"
        hint="Mở mọi tệp LaTeX trong thư mục"
        disabled={busy}
        onClick={onOpenFolder}
      />
    </div>
  </>
);
