/**
 * Reads a .sty file into an insertable catalog (colors, commands, environments, lengths),
 * grouped by the file's own numbered section comments. Derived from the file, so it always
 * matches what TeX loads.
 */

export interface CatalogItem {
  key: string;
  /** Macro / environment / color name as written in LaTeX. */
  label: string;
  /** Comment above the definition, or the value of a length. */
  detail?: string;
  /** Text inserted at the cursor. */
  insert: string;
  /** CSS color for `\definecolor` entries. */
  color?: string;
}

export interface CatalogGroup {
  title: string;
  items: CatalogItem[];
}

export interface PackageSummary {
  description: string;
  version: string;
  dependencies: string[];
  groups: CatalogGroup[];
  count: number;
}

/** Inserts for macros whose generic `{nội dung}` placeholder would be wrong or unhelpful. */
const INSERT_OVERRIDES: Record<string, string> = {
  fastbadge: '\\fastbadge[fastIndigo]{Nhãn}',
  fasthighlight: '\\fasthighlight{đoạn cần nhấn mạnh}',
  fasttag: '\\fasttag{thẻ}',
  fastcode: '\\fastcode{mã}',
  definefastcolor: '\\definefastcolor{tenMau}{HTML}{4F46E5}',
  fasteyebrow: '\\fasteyebrow{Dòng nhỏ phía trên tiêu đề}',
  fastdropcap: '\\fastdropcap{C}{hữ đầu đoạn văn…}',
  fastpullquote: '\\fastpullquote{Câu trích dẫn}{Tác giả}',
  fastgapY: '\\fastgapY{\\fastspaceMD}',
  fastgapX: '\\fastgapX{\\fastspaceSM}',
  fastsetboxsep: '\\fastsetboxsep{\\fastpadBoxRegular}',
};

const KIND_GROUP = { command: 'Lệnh', environment: 'Môi trường', color: 'Màu', length: 'Độ dài' } as const;

function cssColor(model: string, spec: string): string | undefined {
  const m = model.toLowerCase();
  if (m === 'html') return `#${spec.replace(/^#/, '')}`;
  const nums = spec.split(',').map((p) => parseFloat(p.trim()));
  if (m === 'rgb' && nums.length === 3) {
    const [r, g, b] = nums.map((n) => Math.round(n <= 1 ? n * 255 : n));
    return `rgb(${r}, ${g}, ${b})`;
  }
  if (m === 'gray' && nums.length === 1) {
    const g = Math.round(nums[0] * 255);
    return `rgb(${g}, ${g}, ${g})`;
  }
  return undefined;
}

/** `% 3. ĐỘ DÀY ĐƯỜNG KẺ (STROKE …)` -> `Độ dày đường kẻ`. */
function sectionTitle(raw: string): string {
  const t = raw.replace(/\s*\(.*\)\s*$/, '').trim();
  return t.charAt(0) + t.slice(1).toLocaleLowerCase('vi');
}

function commandInsert(name: string, params: number, defaultOpt: string | undefined): string {
  if (INSERT_OVERRIDES[name]) return INSERT_OVERRIDES[name];
  let out = `\\${name}`;
  if (defaultOpt && !defaultOpt.startsWith('\\')) out += `[${defaultOpt}]`;
  const mandatory = params - (defaultOpt !== undefined ? 1 : 0);
  for (let i = 1; i <= mandatory; i++) out += mandatory === 1 ? '{nội dung}' : `{nội dung ${i}}`;
  return out;
}

export function parsePackage(code: string): PackageSummary {
  const provides = /\\ProvidesPackage\{[^}]+\}\[([^\]]*)\]/.exec(code)?.[1]?.trim() ?? '';
  const parts = provides.split(/\s+/).filter(Boolean);
  if (parts[0]?.includes('/')) parts.shift();
  const version = parts[0]?.startsWith('v') ? (parts.shift() ?? '') : '';
  const dependencies = [...code.matchAll(/\\RequirePackage(?:\[[^\]]*\])?\{([^}]+)\}/g)].flatMap((m) =>
    m[1].split(',').map((p) => p.trim())
  );

  const groups: CatalogGroup[] = [];
  const seen = new Set<string>();
  let section: string | null = null;
  const lines = code.split('\n');

  const add = (kind: keyof typeof KIND_GROUP, item: CatalogItem) => {
    if (seen.has(item.key)) return;
    seen.add(item.key);
    const title = section ?? KIND_GROUP[kind];
    let group = groups.find((g) => g.title === title);
    if (!group) groups.push((group = { title, items: [] }));
    group.items.push(item);
  };

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (/^\\endinput\b/.test(line)) break;

    const header = /^%\s*\d+\.\s+(.+)$/.exec(line);
    if (header && /^%\s*=+/.test(lines[i - 1]?.trim() ?? '')) {
      section = sectionTitle(header[1]);
      continue;
    }
    if (line.startsWith('%') || !line) continue;

    const prev = lines[i - 1]?.trim() ?? '';
    const above = prev.startsWith('%') && !/^%\s*=+/.test(prev) ? prev.replace(/^%\s*/, '') : undefined;
    const inline = /[^\\]%\s*(.+)$/.exec(line)?.[1];

    for (const m of line.matchAll(/\\definecolor\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}/g)) {
      const name = m[1].trim();
      if (name.includes('@')) continue;
      add('color', {
        key: `color:${name}`,
        label: name,
        detail: m[2].toUpperCase() === 'HTML' ? `#${m[3].trim()}` : `${m[2]} ${m[3]}`,
        insert: `\\textcolor{${name}}{văn bản}`,
        color: cssColor(m[2], m[3].trim()),
      });
    }

    const cmd = /\\(?:re)?newcommand\*?\s*\{?\\([A-Za-z@]+)\}?(?:\[(\d)\])?(?:\[([^\]]*)\])?/.exec(line);
    if (cmd) {
      if (!cmd[1].includes('@')) {
        add('command', {
          key: `cmd:${cmd[1]}`,
          label: `\\${cmd[1]}`,
          detail: above,
          insert: commandInsert(cmd[1], cmd[2] ? Number(cmd[2]) : 0, cmd[3]),
        });
      }
      continue;
    }

    const def = /^\\def\\([A-Za-z@]+)\{([^}]*)\}/.exec(line);
    if (def) {
      if (!def[1].includes('@')) add('command', { key: `cmd:${def[1]}`, label: `\\${def[1]}`, detail: def[2] || above, insert: `\\${def[1]}` });
      continue;
    }

    const env = /\\(?:re)?newenvironment\{([A-Za-z*0-9]+)\}(?:\[(\d)\])?/.exec(line);
    if (env) {
      const args = Array.from({ length: env[2] ? Number(env[2]) : 0 }, (_, k) => `{tham số ${k + 1}}`).join('');
      add('environment', {
        key: `env:${env[1]}`,
        label: env[1],
        detail: above,
        insert: `\\begin{${env[1]}}${args}\n  \n\\end{${env[1]}}`,
      });
      continue;
    }

    const dim = /\\(?:newdimen|newlength)\s*\{?\\([A-Za-z@]+)\}?/.exec(line);
    if (dim && !dim[1].includes('@')) {
      const value = new RegExp(`\\\\${dim[1]}\\s*=\\s*([-\\d.]+\\s*[a-z]{2})`).exec(code)?.[1];
      add('length', {
        key: `len:${dim[1]}`,
        label: `\\${dim[1]}`,
        detail: [value, inline ?? above].filter(Boolean).join(' — ') || undefined,
        insert: `\\${dim[1]}`,
      });
    }
  }

  return {
    description: parts.join(' '),
    version,
    dependencies,
    groups,
    count: groups.reduce((n, g) => n + g.items.length, 0),
  };
}
