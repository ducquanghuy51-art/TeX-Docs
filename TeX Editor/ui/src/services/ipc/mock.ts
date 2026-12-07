import type {
  CompileResult,
  LatexDiagnostic,
  SourceLocation,
  SyncPoint,
} from '../../types';
import { findActiveBlock } from './latexAnalysis';

const BUILTIN_STY_LOADERS = import.meta.glob<string>('../../../../builtin_packages/*.sty', {
  query: '?raw',
  import: 'default',
});

async function loadBuiltinSty(fileName: string): Promise<string> {
  const base = fileName.split(/[\\/]/).pop() || 'fastcolors.sty';
  const target = base.endsWith('.sty') ? base : `${base}.sty`;
  const key =
    Object.keys(BUILTIN_STY_LOADERS).find((k) => k.endsWith(`/${target}`)) ??
    Object.keys(BUILTIN_STY_LOADERS).find((k) => k.endsWith('/fastcolors.sty'));
  if (!key) return `% Package ${target} not found`;
  return BUILTIN_STY_LOADERS[key]();
}

export function emulateIpcCall<T>(cmd: string, args?: Record<string, unknown>): Promise<T> {
  return new Promise((resolve) => {
    const isFocus = args?.scope === 'focus';
    const delay = isFocus ? 38 : 55; // 38ms for focus mode, 55ms for full cached mode!

    setTimeout(() => {
      switch (cmd) {
        case 'compile_document': {
          const source = (args?.source as string) || '';
          const cursorLine = (args?.cursorLine as number) || 1;
          const activeBlock = isFocus
            ? findActiveBlock(source, cursorLine)
            : undefined;

          // Diagnostics detection
          const diagnostics: LatexDiagnostic[] = [];
          if (source.includes('\\unknowncommand')) {
            diagnostics.push({
              id: 'diag-1',
              line: 42,
              severity: 'error',
              category: 'syntax_error',
              message: 'Undefined control sequence \\unknowncommand',
              contextSnippet: 'l.42 \\unknowncommand{test}',
              help: 'Verify command spelling or import the appropriate package via \\usepackage.',
            });
          }

          // Sample overfull \hbox warning
          diagnostics.push({
            id: 'diag-overfull-1',
            line: 16,
            severity: 'warning',
            category: 'box_warning',
            message: 'Overfull \\hbox (12.4pt too wide) in paragraph at lines 15--18',
            contextSnippet: '...long mathematical formula exceeding text margin boundary...',
            help: 'Adjust spacing, use \\sloppy, or wrap formula with multline / split.',
          });

          const result: CompileResult = {
            success: true,
            pdfPath: isFocus ? '.fasttex/shadow/fasttex_focus.pdf' : '.fasttex/shadow/document.pdf',
            durationMs: delay,
            passes: 1,
            usedFmt: true,
            diagnostics,
            needsRerun: false,
            pageCount: isFocus ? 1 : 5,
            activeBlock,
          };
          resolve(result as T);
          break;
        }

        case 'synctex_forward': {
          const line = (args?.line as number) || 10;
          // Approximate spatial mapping
          const yPos = 120 + ((line % 35) * 18);
          const point: SyncPoint = {
            page: 1,
            x: 95,
            y: yPos,
            width: 410,
            height: 22,
          };
          resolve(point as T);
          break;
        }

        case 'synctex_inverse': {
          const y = (args?.y as number) || 120;
          const estimatedLine = Math.max(1, Math.round((y - 120) / 18));
          const loc: SourceLocation = {
            file: 'document.tex',
            line: estimatedLine,
            column: 1,
          };
          resolve(loc as T);
          break;
        }

        case 'purge_cache': {
          resolve({ success: true, message: 'Purged shadow .aux files and .fmt cache' } as T);
          break;
        }

        case 'export_pdf': {
          resolve({ success: true, exportPath: 'document.pdf' } as T);
          break;
        }

        case 'list_builtin_packages': {
          resolve([
            {
              name: 'fastcolors',
              fileName: 'fastcolors.sty',
              path: '~/.fasttex/packages/fastcolors.sty',
              isBuiltin: true,
              description: 'FastTeX Curated Modern Palette & Color Commands (HEX/RGB & Macros)',
            },
            {
              name: 'fastspacing',
              fileName: 'fastspacing.sty',
              path: '~/.fasttex/packages/fastspacing.sty',
              isBuiltin: true,
              description: 'FastTeX Modern Metric & Spacing System (4pt/8pt Grid, Radius, Padding & Utilities)',
            },
            {
              name: 'fasttypography',
              fileName: 'fasttypography.sty',
              path: '~/.fasttex/packages/fasttypography.sty',
              isBuiltin: true,
              description: 'FastTeX Modular Typography System (Major Third Scale, Line-height & Editorial Drop Caps)',
            },
          ] as T);
          break;
        }

        case 'read_package_content': {
          const fn = (args?.fileName as string) || '';
          void loadBuiltinSty(fn).then((text) => resolve(text as T));
          break;
        }

        case 'save_builtin_package': {
          resolve({ success: true, message: 'Đã lưu thành công gói tùy chỉnh vào ~/.fasttex/packages' } as T);
          break;
        }

        case 'delete_builtin_package': {
          resolve({ success: true, message: 'Đã xóa thành công gói tùy chỉnh' } as T);
          break;
        }

        case 'open_packages_directory': {
          resolve({ success: true, message: '~/.fasttex/packages' } as T);
          break;
        }

        case 'choose_project_directory': {
          resolve(null as T);
          break;
        }

        case 'session_current':
        case 'open_external_file':
        case 'open_external_folder':
        case 'create_project':
        case 'open_project_file':
        case 'open_recent':
        case 'rename_file':
        case 'remove_file':
        case 'set_root_file': {
          const isProject = cmd === 'create_project' || cmd === 'open_project_file';
          const files = (args?.files as Record<string, string>) ?? {
            'document.tex': `\\documentclass{report}\n\\usepackage{fastcolors}\n\\begin{document}\n\\title{Demo}\n\\maketitle\n\\end{document}`,
          };
          resolve({
            mode: isProject ? 'project' : 'external',
            name: (args?.name as string) || 'document.tex',
            location: (args?.path as string) || 'workspaces/default/document.tex',
            workDir: 'workspaces/default',
            rootFile: (args?.rootFile as string) || (files['document.tex'] !== undefined ? 'document.tex' : Object.keys(files)[0]),
            engine: null,
            files,
            assets: [],
          } as T);
          break;
        }

        case 'recent_sessions':
        case 'choose_files': {
          resolve([] as T);
          break;
        }

        case 'suggest_project_path': {
          resolve(`~/.fasttex/projects/${(args?.name as string) || 'du_an'}.ftproj` as T);
          break;
        }

        case 'choose_tex_file':
        case 'choose_project_file':
        case 'choose_new_project_path': {
          resolve(null as T);
          break;
        }

        case 'save_file':
        case 'save_all_files': {
          resolve({ success: true, message: 'Thao tác thành công' } as T);
          break;
        }

        default:
          resolve({} as T);
      }
    }, delay);
  });
}
