import type { TeXEngine } from '../types';

/** `demos/<style-id>/demo.json`: one ready-made project per document style. */
interface DemoManifest {
  name: string;
  engine: TeXEngine;
  root: string;
  summary: string;
  pages: [number, number];
  /** Style packages copied into the project so it compiles on any machine. */
  packages: string[];
  /** Set for a package guide (`demos/pkg-*`): the `.sty` file it documents. */
  package?: string;
}

export interface DemoProject extends DemoManifest {
  styleId: string;
}

const DEMO_DIR = '../../../demos/';
const PACKAGE_DIR = '../../../builtin_packages/';

const manifests = import.meta.glob<DemoManifest>('../../../demos/*/demo.json', { eager: true, import: 'default' });
// Lazy: sources are only fetched when a demo is created.
const sources = import.meta.glob<string>('../../../demos/**/*.tex', { query: '?raw', import: 'default' });
const packages = import.meta.glob<string>('../../../builtin_packages/*.sty', { query: '?raw', import: 'default' });

export const DEMO_PROJECTS: DemoProject[] = Object.entries(manifests)
  .map(([path, manifest]) => ({ ...manifest, styleId: path.slice(DEMO_DIR.length).split('/')[0] }))
  .sort((a, b) => a.styleId.localeCompare(b.styleId));

export const demoForStyle = (styleId: string) => DEMO_PROJECTS.find((d) => d.styleId === styleId) ?? null;

export const PACKAGE_GUIDES = DEMO_PROJECTS.filter((d) => d.package);

export const demoForPackage = (fileName: string) => PACKAGE_GUIDES.find((d) => d.package === fileName) ?? null;

/** Every file of the demo (paths relative to the project root) plus its style packages. */
export async function loadDemoFiles(demo: DemoProject): Promise<Record<string, string>> {
  const prefix = `${DEMO_DIR}${demo.styleId}/`;
  const entries = await Promise.all(
    Object.entries(sources)
      .filter(([path]) => path.startsWith(prefix))
      .map(async ([path, load]) => [path.slice(prefix.length), await load()] as const)
  );
  const pkgs = await Promise.all(
    demo.packages.map(async (name) => {
      const load = packages[`${PACKAGE_DIR}${name}`];
      if (!load) throw new Error(`Dự án mẫu thiếu gói ${name}`);
      return [name, await load()] as const;
    })
  );
  return Object.fromEntries([...entries, ...pkgs]);
}
