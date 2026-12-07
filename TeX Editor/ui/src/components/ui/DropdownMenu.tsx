import React, { useEffect, useState } from 'react';
import { Check, ChevronDown } from 'lucide-react';

interface DropdownMenuProps {
  /** Renders the trigger; call `toggle` from its onClick. */
  trigger: (state: { open: boolean; toggle: () => void }) => React.ReactNode;
  /** Menu body; `close` dismisses the menu (items close it automatically). */
  children: (close: () => void) => React.ReactNode;
  align?: 'left' | 'right';
  widthClass?: string;
  className?: string;
}

/** Click-outside / Escape aware popover menu used by every dropdown in the app. */
export const DropdownMenu: React.FC<DropdownMenuProps> = ({
  trigger,
  children,
  align = 'left',
  widthClass = 'w-60',
  className = '',
}) => {
  const [open, setOpen] = useState(false);
  const close = () => setOpen(false);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setOpen(false);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open]);

  return (
    <div className={`relative inline-flex ${className}`}>
      {trigger({ open, toggle: () => setOpen((v) => !v) })}
      {open && (
        <>
          <div className="fixed inset-0 z-40" onClick={close} />
          <div
            className={`absolute ${align === 'right' ? 'right-0' : 'left-0'} top-full mt-1 ${widthClass} max-h-[70vh] overflow-y-auto rounded-lg bg-[#16161B] border border-white/[0.1] shadow-2xl py-1 z-50 text-xs`}
          >
            {children(close)}
          </div>
        </>
      )}
    </div>
  );
};

export const MenuLabel: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <div className="px-3 pt-1.5 pb-0.5 text-[9.5px] uppercase tracking-wider font-semibold text-zinc-500">{children}</div>
);

export const MenuSeparator: React.FC = () => <div className="my-1 border-t border-white/[0.06]" />;

interface MenuItemProps {
  icon?: React.ReactNode;
  label: React.ReactNode;
  hint?: string;
  shortcut?: string;
  /** Shows a check mark slot; `true` renders the check. */
  checked?: boolean;
  disabled?: boolean;
  onSelect: () => void;
  close?: () => void;
}

export const MenuItem: React.FC<MenuItemProps> = ({ icon, label, hint, shortcut, checked, disabled, onSelect, close }) => (
  <button
    type="button"
    disabled={disabled}
    onClick={() => {
      close?.();
      onSelect();
    }}
    className="w-full flex items-center gap-2 px-3 py-1.5 text-left text-zinc-200 hover:bg-white/[0.06] disabled:opacity-40 disabled:hover:bg-transparent transition-colors"
  >
    {checked !== undefined && (
      <span className="w-3 shrink-0 text-indigo-300">{checked && <Check size={12} />}</span>
    )}
    {icon && <span className="w-4 flex justify-center shrink-0 text-zinc-400">{icon}</span>}
    <span className="flex-1 min-w-0">
      <span className="block truncate">{label}</span>
      {hint && <span className="block text-[10px] text-zinc-500 truncate">{hint}</span>}
    </span>
    {shortcut && <kbd className="text-[9.5px] font-mono text-zinc-500 shrink-0">{shortcut}</kbd>}
  </button>
);

/** Standard compact trigger button with a caret. */
export const MenuTrigger: React.FC<{
  open: boolean;
  onClick: () => void;
  title?: string;
  children: React.ReactNode;
  className?: string;
  caret?: boolean;
}> = ({ open, onClick, title, children, className = '', caret = true }) => (
  <button
    type="button"
    onClick={onClick}
    title={title}
    className={`flex items-center gap-1.5 h-[26px] px-2 rounded-md text-xs font-medium border transition-colors ${
      open
        ? 'bg-white/[0.1] border-white/[0.15] text-zinc-100'
        : 'bg-[#16161B] border-white/[0.08] text-zinc-300 hover:text-zinc-100 hover:bg-[#1E1E25]'
    } ${className}`}
  >
    {children}
    {caret && <ChevronDown size={11} className={`text-zinc-500 transition-transform ${open ? 'rotate-180' : ''}`} />}
  </button>
);
