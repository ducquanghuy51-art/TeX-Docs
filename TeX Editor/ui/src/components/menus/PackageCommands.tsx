import React, { useMemo } from 'react';
import { Check, CornerDownLeft } from 'lucide-react';
import type { CatalogItem, PackageSummary } from '../../data/packageCatalog';

interface PackageCommandsProps {
  summary: PackageSummary;
  query: string;
  insertedKey: string | null;
  onInsert: (item: CatalogItem) => void;
}

const fold = (s: string) =>
  s
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/đ/gi, 'd')
    .toLowerCase();

/** Colors, commands, environments and lengths of one package; each row inserts at the cursor. */
export const PackageCommands: React.FC<PackageCommandsProps> = ({ summary, query, insertedKey, onInsert }) => {
  const groups = useMemo(() => {
    const q = fold(query.trim());
    if (!q) return summary.groups;
    return summary.groups
      .map((g) => ({ ...g, items: g.items.filter((i) => fold(`${i.label} ${i.detail ?? ''} ${g.title}`).includes(q)) }))
      .filter((g) => g.items.length > 0);
  }, [summary, query]);

  if (summary.count === 0) {
    return (
      <div className="py-10 text-center text-zinc-500 leading-relaxed">
        Gói này chưa định nghĩa lệnh, màu hay môi trường nào.
        <br />
        Mở tab <b className="text-zinc-300">Mã nguồn</b> để thêm <span className="font-mono">\newcommand</span>,{' '}
        <span className="font-mono">\definecolor</span>…
      </div>
    );
  }
  if (groups.length === 0) return <div className="py-10 text-center text-zinc-500">Không có mục nào khớp “{query}”.</div>;

  return (
    <div className="space-y-5">
      {groups.map((g) => (
        <section key={g.title}>
          <h3 className="px-1 pb-1.5 text-[10px] uppercase tracking-wider font-semibold text-zinc-500">
            {g.title} <span className="text-zinc-600 font-mono normal-case">({g.items.length})</span>
          </h3>
          <div className="rounded-lg border border-white/[0.06] divide-y divide-white/[0.05] overflow-hidden">
            {g.items.map((item) => (
              <div key={item.key} className="group flex items-center gap-3 px-3 py-1.5 hover:bg-white/[0.03]">
                {item.color && (
                  <span className="w-5 h-5 rounded border border-white/[0.15] shrink-0" style={{ backgroundColor: item.color }} />
                )}
                <div className="w-56 shrink-0 min-w-0">
                  <div className="font-mono text-[11.5px] text-zinc-100 truncate">{item.label}</div>
                  {item.detail && <div className="text-[10.5px] text-zinc-500 truncate" title={item.detail}>{item.detail}</div>}
                </div>
                <code className="flex-1 min-w-0 truncate font-mono text-[10.5px] text-zinc-500" title={item.insert}>
                  {item.insert.replace(/\n/g, ' ')}
                </code>
                <button
                  onClick={() => onInsert(item)}
                  title="Chèn vào vị trí con trỏ trong tệp đang mở"
                  className={`flex items-center gap-1 px-2 py-1 rounded text-[10.5px] shrink-0 ${
                    insertedKey === item.key
                      ? 'text-emerald-300 bg-emerald-500/10'
                      : 'text-zinc-400 bg-white/[0.04] hover:text-zinc-100 hover:bg-indigo-500/20 opacity-60 group-hover:opacity-100'
                  }`}
                >
                  {insertedKey === item.key ? <Check size={11} /> : <CornerDownLeft size={11} />}
                  {insertedKey === item.key ? 'Đã chèn' : 'Chèn'}
                </button>
              </div>
            ))}
          </div>
        </section>
      ))}
    </div>
  );
};
