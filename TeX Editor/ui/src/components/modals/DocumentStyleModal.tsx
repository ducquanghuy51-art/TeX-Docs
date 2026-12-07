import React, { useEffect, useMemo, useState } from 'react';
import {
  BookOpen,
  Check,
  ChevronDown,
  ChevronRight,
  Copy,
  FileText,
  GraduationCap,
  LayoutGrid,
  Palette,
  Search,
  Sparkles,
  TrendingUp,
  Wand2,
  X,
} from 'lucide-react';
import { IpcService } from '../../services/ipc';
import { DOCUMENT_CATEGORIES } from '../../data/themes';
import type { DocumentCategoryId, DocumentStyleOption } from '../../types/theme';
import {
  ALL_STYLES,
  detectStyle,
  styleFileName,
  styleTemplateFileName,
  styleUsepackageLine,
} from '../../data/styleLine';
import { engineLabel } from '../../data/engines';
import { demoForStyle } from '../../data/demoProjects';

interface DocumentStyleModalProps {
  onClose: () => void;
  /** Root file name and text: marks the style in use. */
  rootFileName: string;
  rootSource: string;
  onApplyStyle: (style: DocumentStyleOption) => void;
  /** Opens this style's demo project (reusing the copy made earlier). */
  onOpenDemo: (style: DocumentStyleOption) => void;
}

const CATEGORY_ICON: Record<DocumentCategoryId, React.ReactNode> = {
  book: <BookOpen size={13} />,
  paper: <FileText size={13} />,
  business: <TrendingUp size={13} />,
  education: <GraduationCap size={13} />,
};

const fold = (s: string) =>
  s
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/đ/gi, 'd')
    .toLowerCase();

const CopyButton: React.FC<{ text: string; copied: boolean; onCopy: () => void }> = ({ text, copied, onCopy }) => (
  <button
    onClick={() => {
      navigator.clipboard.writeText(text);
      onCopy();
    }}
    className="flex items-center gap-1 px-2 py-0.5 rounded text-[10.5px] text-zinc-400 hover:text-zinc-100 hover:bg-white/[0.08]"
  >
    {copied ? <Check size={11} className="text-emerald-400" /> : <Copy size={11} />}
    {copied ? 'Đã sao chép' : 'Sao chép'}
  </button>
);

/** Full-screen picker: browse document styles, apply one to the root file or start a file from its template. */
export const DocumentStyleModal: React.FC<DocumentStyleModalProps> = ({
  onClose,
  rootFileName,
  rootSource,
  onApplyStyle,
  onOpenDemo,
}) => {
  const current = useMemo(() => detectStyle(rootSource), [rootSource]);
  const [category, setCategory] = useState<DocumentCategoryId | 'all'>(current?.categoryId ?? 'all');
  const [query, setQuery] = useState('');
  const [selectedId, setSelectedId] = useState(current?.id ?? ALL_STYLES[0].id);
  const [sourceOpen, setSourceOpen] = useState(false);
  const [sty, setSty] = useState<{ file: string; code: string } | null>(null);
  const [copied, setCopied] = useState<string | null>(null);

  const style = ALL_STYLES.find((s) => s.id === selectedId) ?? ALL_STYLES[0];
  const fileName = styleFileName(style);
  const usepackage = styleUsepackageLine(style);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);

  useEffect(() => {
    if (!sourceOpen || sty?.file === fileName) return;
    let alive = true;
    IpcService.readPackageContent(fileName)
      .then((code) => alive && setSty({ file: fileName, code }))
      .catch(() => alive && setSty({ file: fileName, code: `% Không tìm thấy ${fileName} trong kho gói` }));
    return () => {
      alive = false;
    };
  }, [sourceOpen, fileName, sty?.file]);

  const groups = useMemo(() => {
    const q = fold(query.trim());
    return DOCUMENT_CATEGORIES.filter((c) => q || category === 'all' || c.id === category)
      .map((c) => ({
        category: c,
        styles: c.styles.filter(
          (s) => !q || fold(`${s.name} ${s.englishName} ${s.description} ${s.fontName} ${s.badge}`).includes(q)
        ),
      }))
      .filter((g) => g.styles.length > 0);
  }, [category, query]);

  const markCopied = (id: string) => {
    setCopied(id);
    setTimeout(() => setCopied((c) => (c === id ? null : c)), 1500);
  };

  const cat = DOCUMENT_CATEGORIES.find((c) => c.id === style.categoryId);
  const isCurrent = current?.id === style.id;
  const demo = demoForStyle(style.id);
  const styCode = sty?.file === fileName ? sty.code : 'Đang tải…';

  return (
    <div
      className="fixed inset-0 z-50 flex flex-col bg-surface-modal text-zinc-200 text-xs"
      role="dialog"
      aria-modal="true"
      aria-label="Phong cách tài liệu"
    >
      {/* Đầu trang */}
      <header className="h-[52px] shrink-0 px-4 flex items-center gap-3 border-b border-white/[0.08] bg-surface-panel">
        <Palette size={16} className="text-pink-400" />
        <div className="min-w-0">
          <div className="text-sm font-semibold text-zinc-100">Phong cách tài liệu</div>
          <div className="text-[10.5px] text-zinc-500 truncate">Chọn giao diện cho {rootFileName || 'tệp gốc'}</div>
        </div>
        <div className="flex-1" />
        <div className="relative w-72">
          <Search size={12} className="absolute left-2.5 top-2 text-zinc-500" />
          <input
            autoFocus
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Tìm theo tên, phông, mô tả…"
            className="w-full h-7 pl-7 pr-2 rounded-md bg-black/40 border border-white/[0.1] text-xs placeholder:text-zinc-600 focus:outline-none focus:border-pink-500/60"
          />
        </div>
        <button
          onClick={onClose}
          title="Đóng (Esc)"
          aria-label="Đóng"
          className="p-1.5 rounded-md text-zinc-400 hover:text-zinc-100 hover:bg-white/[0.08]"
        >
          <X size={16} />
        </button>
      </header>

      <div className="flex-1 flex min-h-0">
        {/* Cột trái: thể loại + danh sách */}
        <aside className="w-[340px] shrink-0 flex flex-col border-r border-white/[0.08] bg-surface-panel">
          <div className="p-2 flex flex-col gap-0.5 border-b border-white/[0.06]">
            {[{ id: 'all' as const, name: 'Tất cả', count: ALL_STYLES.length }, ...DOCUMENT_CATEGORIES.map((c) => ({ id: c.id, name: c.name, count: c.styles.length }))].map(
              (c) => {
                const active = category === c.id && !query;
                return (
                  <button
                    key={c.id}
                    onClick={() => setCategory(c.id)}
                    className={`w-full flex items-center gap-2 px-2 py-1.5 rounded-md text-[11.5px] text-left ${
                      active ? 'bg-pink-500/15 text-pink-200' : 'text-zinc-400 hover:text-zinc-200 hover:bg-white/[0.05]'
                    }`}
                  >
                    <span className="w-4 flex justify-center shrink-0">{c.id === 'all' ? <LayoutGrid size={13} /> : CATEGORY_ICON[c.id]}</span>
                    <span className="flex-1 min-w-0 truncate">{c.name}</span>
                    <span className={`font-mono text-[10.5px] ${active ? 'text-pink-300/70' : 'text-zinc-600'}`}>{c.count}</span>
                  </button>
                );
              }
            )}
          </div>

          <div className="flex-1 overflow-y-auto p-2 space-y-3">
            {groups.length === 0 && <div className="px-2 py-6 text-center text-zinc-500">Không có phong cách nào khớp “{query}”.</div>}
            {groups.map((g) => (
              <div key={g.category.id}>
                <div className="px-1.5 pb-1 text-[9.5px] uppercase tracking-wider font-semibold text-zinc-500">{g.category.name}</div>
                {g.styles.map((s) => (
                  <button
                    key={s.id}
                    onClick={() => setSelectedId(s.id)}
                    className={`w-full flex items-center gap-2 px-2 py-1.5 rounded-md text-left ${
                      s.id === style.id ? 'bg-white/[0.08] text-zinc-100' : 'text-zinc-300 hover:bg-white/[0.04]'
                    }`}
                  >
                    <span className="flex gap-0.5 shrink-0">
                      <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: s.primaryColor }} />
                      <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: s.accentColor }} />
                    </span>
                    <span className="flex-1 min-w-0 truncate">{s.name}</span>
                    {current?.id === s.id && <span className="text-[9.5px] px-1 rounded bg-emerald-500/15 text-emerald-300 shrink-0">Đang dùng</span>}
                    {s.requiredEngine && <span className="text-[9.5px] px-1 rounded bg-amber-500/15 text-amber-300 shrink-0">{engineLabel(s.requiredEngine)}</span>}
                  </button>
                ))}
              </div>
            ))}
          </div>
        </aside>

        {/* Cột phải: chi tiết */}
        <main className="flex-1 min-w-0 overflow-y-auto">
          <div className="max-w-3xl mx-auto p-6 space-y-5">
            <div className="space-y-2">
              <div className="flex items-center gap-2 text-[11px] text-zinc-500">
                {CATEGORY_ICON[style.categoryId]}
                {cat?.name}
                {isCurrent && <span className="px-1.5 rounded bg-emerald-500/15 text-emerald-300">Đang dùng trong {rootFileName}</span>}
              </div>
              <div className="flex items-center gap-3">
                <span className="flex gap-1">
                  <span className="w-4 h-4 rounded-full" style={{ backgroundColor: style.primaryColor }} title={style.primaryColor} />
                  <span className="w-4 h-4 rounded-full" style={{ backgroundColor: style.accentColor }} title={style.accentColor} />
                </span>
                <h2 className="text-lg font-semibold text-zinc-50">{style.name}</h2>
                <span className="text-zinc-500">{style.englishName}</span>
              </div>
              <p className="text-[12.5px] text-zinc-400 leading-relaxed">{style.description}</p>
            </div>

            <div className="flex flex-wrap items-center gap-2">
              <button
                onClick={() => onApplyStyle(style)}
                className="flex items-center gap-1.5 px-3.5 py-2 rounded-md bg-pink-600 hover:bg-pink-500 text-white font-semibold"
              >
                <Wand2 size={13} /> {isCurrent ? 'Áp dụng lại' : 'Áp dụng vào tài liệu'}
              </button>
              {demo && (
                <button
                  onClick={() => onOpenDemo(style)}
                  className="flex items-center gap-1.5 px-3.5 py-2 rounded-md bg-white/[0.06] hover:bg-white/[0.1] border border-white/[0.08] text-zinc-200"
                >
                  <Sparkles size={13} /> Mở dự án mẫu
                </button>
              )}
            </div>
            <div className="text-[11px] text-zinc-500 leading-relaxed -mt-2">
              <b className="text-zinc-400">Áp dụng</b>: thêm hoặc thay dòng bên dưới trong phần mở đầu của {rootFileName}, rồi biên dịch lại.
              {demo && (
                <>
                  <br />
                  <b className="text-zinc-400">Dự án mẫu</b>: mở một tài liệu hoàn chỉnh ({demo.pages[0]}–{demo.pages[1]} trang) viết bằng phong cách này thành dự án riêng và biên dịch ngay; lần sau mở lại đúng bản đó.
                </>
              )}
            </div>

            <section className="rounded-lg border border-white/[0.08] overflow-hidden">
              <div className="flex items-center justify-between px-3 py-1.5 bg-white/[0.03] border-b border-white/[0.06]">
                <span className="text-[11px] font-medium text-zinc-300">Dòng sẽ chèn vào phần mở đầu</span>
                <CopyButton text={usepackage} copied={copied === 'line'} onCopy={() => markCopied('line')} />
              </div>
              <pre className="px-3 py-2 font-mono text-[12px] text-pink-200 select-text overflow-x-auto">{usepackage}</pre>
            </section>

            <dl className="grid grid-cols-2 gap-px rounded-lg overflow-hidden border border-white/[0.08] bg-white/[0.06]">
              {[
                ['Lớp tài liệu', `\\documentclass[${style.classOptions}]{${style.documentClass}}`, true],
                ['Phông chữ', style.fontName, false],
                [
                  'Động cơ',
                  style.requiredEngine ? `${engineLabel(style.requiredEngine)} — áp dụng sẽ tự chuyển sang động cơ này` : 'pdfLaTeX, XeLaTeX hoặc LuaLaTeX',
                  false,
                ],
                ['Tệp gói', fileName, true],
              ].map(([label, value, mono]) => (
                <div key={label as string} className="bg-surface-panel px-3 py-2">
                  <dt className="text-[10px] uppercase tracking-wider text-zinc-500">{label}</dt>
                  <dd className={`mt-0.5 text-zinc-200 ${mono ? 'font-mono text-[11.5px]' : ''}`}>{value}</dd>
                </div>
              ))}
            </dl>

            {style.features.length > 0 && (
              <section>
                <h3 className="text-[11px] font-medium text-zinc-300 mb-1.5">Đặc điểm</h3>
                <ul className="space-y-1">
                  {style.features.map((f) => (
                    <li key={f} className="flex gap-2 text-zinc-400">
                      <Check size={12} className="text-emerald-400 shrink-0 mt-0.5" />
                      {f}
                    </li>
                  ))}
                </ul>
              </section>
            )}

            <section className="rounded-lg border border-white/[0.08]">
              <button onClick={() => setSourceOpen((v) => !v)} className="w-full flex items-center gap-1.5 px-3 py-2 text-[11px] font-medium text-zinc-300 hover:bg-white/[0.03]">
                {sourceOpen ? <ChevronDown size={12} /> : <ChevronRight size={12} />}
                Mã nguồn
                <span className="text-zinc-500 font-normal">— văn bản mẫu và tệp {fileName}</span>
              </button>
              {sourceOpen && (
                <div className="border-t border-white/[0.06] divide-y divide-white/[0.06]">
                  {[
                    { id: 'tex', title: `Văn bản mẫu (${styleTemplateFileName(style)})`, code: style.sampleTemplate },
                    { id: 'sty', title: fileName, code: styCode },
                  ].map((b) => (
                    <div key={b.id}>
                      <div className="flex items-center justify-between px-3 py-1.5">
                        <span className="font-mono text-[11px] text-zinc-400">{b.title}</span>
                        <CopyButton text={b.code} copied={copied === b.id} onCopy={() => markCopied(b.id)} />
                      </div>
                      <pre className="px-3 pb-3 max-h-80 overflow-auto font-mono text-[11px] leading-relaxed text-zinc-300 select-text whitespace-pre">{b.code}</pre>
                    </div>
                  ))}
                </div>
              )}
            </section>
          </div>
        </main>
      </div>
    </div>
  );
};
