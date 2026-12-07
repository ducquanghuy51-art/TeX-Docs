import React, { useState } from 'react';
import { ChevronDown, ChevronRight } from 'lucide-react';

interface CollapsibleProps {
  title: React.ReactNode;
  count?: number;
  defaultOpen?: boolean;
  /** Buttons shown at the right of the header (clicks don't toggle). */
  actions?: React.ReactNode;
  children: React.ReactNode;
}

/** Sidebar section with a small uppercase header that folds its content. */
export const Collapsible: React.FC<CollapsibleProps> = ({ title, count, defaultOpen = true, actions, children }) => {
  const [open, setOpen] = useState(defaultOpen);
  return (
    <section className="border-b border-white/[0.06]">
      <div className="flex items-center gap-1 px-2 h-7">
        <button
          type="button"
          onClick={() => setOpen((v) => !v)}
          className="flex-1 min-w-0 flex items-center gap-1 text-[9.5px] uppercase tracking-wider font-semibold text-zinc-500 hover:text-zinc-300"
        >
          {open ? <ChevronDown size={11} /> : <ChevronRight size={11} />}
          <span className="truncate">{title}</span>
          {count !== undefined && <span className="text-zinc-600 font-mono normal-case">({count})</span>}
        </button>
        {actions && <div className="flex items-center gap-0.5 shrink-0">{actions}</div>}
      </div>
      {open && <div className="px-1.5 pb-2">{children}</div>}
    </section>
  );
};
