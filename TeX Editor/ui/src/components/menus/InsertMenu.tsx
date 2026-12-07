import React from 'react';
import { Boxes, Code2, HelpCircle, Image, Plus, Sigma, Table, Type, Workflow } from 'lucide-react';
import { DropdownMenu, MenuItem, MenuLabel, MenuSeparator, MenuTrigger } from '../ui/DropdownMenu';
import { SNIPPET_GROUPS } from '../../data/snippets';

const ICONS: Record<string, React.ReactNode> = {
  chapter: <Type size={12} />,
  section: <Type size={11} />,
  subsection: <Type size={10} />,
  equation: <Sigma size={12} />,
  align: <Sigma size={12} />,
  figure: <Image size={12} />,
  table: <Table size={12} />,
  tcolorbox: <Boxes size={12} />,
  tikz: <Workflow size={12} />,
  code: <Code2 size={12} />,
  problem: <HelpCircle size={12} />,
};

/** "Chèn ▾": LaTeX snippets inserted at the cursor of the active file. */
export const InsertMenu: React.FC<{ onInsert: (code: string) => void }> = ({ onInsert }) => (
  <DropdownMenu
    align="right"
    widthClass="w-56"
    trigger={({ open, toggle }) => (
      <MenuTrigger open={open} onClick={toggle} title="Chèn khối LaTeX tại vị trí con trỏ">
        <Plus size={12} className="text-emerald-400" />
        <span>Chèn</span>
      </MenuTrigger>
    )}
  >
    {(close) =>
      SNIPPET_GROUPS.map((group, gi) => (
        <React.Fragment key={group.id}>
          {gi > 0 && <MenuSeparator />}
          <MenuLabel>{group.label}</MenuLabel>
          {group.items.map((s) => (
            <MenuItem
              key={s.id}
              icon={ICONS[s.id]}
              label={s.label}
              hint={s.hint}
              close={close}
              onSelect={() => onInsert(s.code)}
            />
          ))}
        </React.Fragment>
      ))
    }
  </DropdownMenu>
);
