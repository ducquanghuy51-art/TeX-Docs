import React from 'react';
import { Boxes, FolderOpen, MoreHorizontal, Palette, Plus, RefreshCw, Stethoscope, Trash2 } from 'lucide-react';
import { DropdownMenu, MenuItem, MenuLabel, MenuSeparator, MenuTrigger } from '../ui/DropdownMenu';

interface MoreMenuProps {
  onOpenWorkspace: () => void;
  onCreateProject: () => void;
  onOpenStyles: () => void;
  onOpenLibrary: () => void;
  onRebuildFmt: () => void;
  onPurgeCache: () => void;
  overfullHighlight: boolean;
  onToggleOverfull: () => void;
  onOpenDiagnostics: () => void;
}

/** "⋯": less frequent commands, grouped by what they act on. */
export const MoreMenu: React.FC<MoreMenuProps> = (p) => (
  <DropdownMenu
    align="right"
    widthClass="w-64"
    trigger={({ open, toggle }) => (
      <MenuTrigger open={open} onClick={toggle} title="Thêm lệnh: dự án, giao diện và gói, biên dịch" caret={false} className="!px-1.5">
        <MoreHorizontal size={14} />
      </MenuTrigger>
    )}
  >
    {(close) => (
      <>
        <MenuLabel>Dự án</MenuLabel>
        <MenuItem icon={<FolderOpen size={12} />} label="Quản lý dự án…" hint="Mở, nhập, xuất, dự án gần đây" onSelect={p.onOpenWorkspace} close={close} />
        <MenuItem icon={<Plus size={12} />} label="Tạo dự án mới…" onSelect={p.onCreateProject} close={close} />

        <MenuSeparator />
        <MenuLabel>Giao diện &amp; gói</MenuLabel>
        <MenuItem icon={<Palette size={12} />} label="Phong cách tài liệu…" hint="Sách, bài báo, báo cáo, đề thi…" onSelect={p.onOpenStyles} close={close} />
        <MenuItem icon={<Boxes size={12} />} label="Gói TeX…" hint="Xem lệnh, sửa hoặc tạo gói .sty" shortcut="Ctrl+L" onSelect={p.onOpenLibrary} close={close} />

        <MenuSeparator />
        <MenuLabel>Biên dịch</MenuLabel>
        <MenuItem icon={<Stethoscope size={12} />} label="Bảng chẩn đoán lỗi" shortcut="Ctrl+Shift+D" onSelect={p.onOpenDiagnostics} close={close} />
        <MenuItem checked={p.overfullHighlight} label="Tô vùng tràn lề (overfull \hbox)" onSelect={p.onToggleOverfull} close={close} />
        <MenuItem icon={<RefreshCw size={12} />} label="Dựng lại .fmt và biên dịch" hint="Khi đổi phần mở đầu mà PDF không cập nhật" onSelect={p.onRebuildFmt} close={close} />
        <MenuItem icon={<Trash2 size={12} />} label="Xóa bộ nhớ đệm biên dịch" hint="Xóa .aux, .fmt trong thư mục shadow" onSelect={p.onPurgeCache} close={close} />
      </>
    )}
  </DropdownMenu>
);
