import React from 'react';
import { PACKAGE_GUIDES, type DemoProject } from '../../../data/demoProjects';
import { DemoCard, SectionTitle } from './shared';
import { DEMO_GROUPS } from './utils';

interface DemosTabProps {
  busy: boolean;
  onCreateDemo: (demo: DemoProject) => void;
}

export const DemosTab: React.FC<DemosTabProps> = ({ busy, onCreateDemo }) => (
  <>
    <SectionTitle
      title="Dự án mẫu"
      sub="Mỗi phong cách và mỗi gói TeX có một tài liệu hoàn chỉnh để xem thực tế. Tạo xong bạn được một dự án riêng, sửa thoải mái mà không ảnh hưởng bản mẫu."
    />
    {DEMO_GROUPS.map((g) => (
      <section key={g.name} className="space-y-2">
        <h3 className="text-[11px] font-semibold uppercase tracking-wide text-zinc-500">{g.name}</h3>
        <div className="grid grid-cols-2 gap-2">
          {g.items.map(({ style, demo }) => (
            <DemoCard
              key={demo.styleId}
              demo={demo}
              title={style.name}
              swatches={[style.primaryColor, style.accentColor]}
              disabled={busy}
              onCreate={onCreateDemo}
            />
          ))}
        </div>
      </section>
    ))}
    <section className="space-y-2">
      <h3 className="text-[11px] font-semibold uppercase tracking-wide text-zinc-500">Hướng dẫn gói TeX</h3>
      <div className="grid grid-cols-2 gap-2">
        {PACKAGE_GUIDES.map((demo) => (
          <DemoCard key={demo.styleId} demo={demo} title={demo.package ?? ''} mono disabled={busy} onCreate={onCreateDemo} />
        ))}
      </div>
    </section>
  </>
);
