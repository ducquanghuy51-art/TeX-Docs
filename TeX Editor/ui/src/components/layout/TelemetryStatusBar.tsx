import { AlertCircle, AlertTriangle, CheckCircle2, Database, FileText, Flame, Layers, Zap } from 'lucide-react';
import { engineLabel } from '../../data/engines';
import type { CompilationScope, LatexDiagnostic, SessionMode, TelemetryData } from '../../types';

interface TelemetryStatusBarProps {
  telemetry: TelemetryData;
  diagnostics: LatexDiagnostic[];
  scope: CompilationScope;
  isCompiling: boolean;
  cursorLine: number;
  activeFileName: string;
  sessionMode?: SessionMode;
  sessionName?: string;
  sessionLocation?: string;
  onOpenDiagnostics: () => void;
  onOpenWorkspace: () => void;
}

const SEP = <span className="w-px h-3 bg-white/[0.08]" />;

/** Bottom bar: where you are, how the last build went, and the problem count. */
export const TelemetryStatusBar: React.FC<TelemetryStatusBarProps> = ({
  telemetry,
  diagnostics,
  scope,
  isCompiling,
  cursorLine,
  activeFileName,
  sessionMode,
  sessionName,
  sessionLocation,
  onOpenDiagnostics,
  onOpenWorkspace,
}) => {
  const errors = diagnostics.filter((d) => d.severity === 'error').length;
  const warnings = diagnostics.filter((d) => d.severity === 'warning').length;

  return (
    <footer className="h-[24px] min-h-[24px] w-full bg-[#0D0D10] border-t border-white/[0.08] px-2 flex items-center justify-between gap-3 text-[10.5px] select-none text-zinc-400 z-30">
      <div className="flex items-center gap-2.5 min-w-0">
        {sessionMode && (
          <button
            onClick={onOpenWorkspace}
            title={`${sessionLocation ?? ''}\nBấm để quản lý dự án`}
            className={`flex items-center gap-1.5 px-1.5 h-[18px] rounded min-w-0 ${
              sessionMode === 'project' ? 'bg-sky-500/15 text-sky-200' : 'bg-amber-500/15 text-amber-200'
            }`}
          >
            {sessionMode === 'project' ? <Database size={11} /> : <FileText size={11} />}
            <span className="font-semibold shrink-0">{sessionMode === 'project' ? 'Dự án' : 'Tệp ngoài'}</span>
            {sessionName && <span className="truncate max-w-[220px] text-zinc-300">{sessionName}</span>}
          </button>
        )}

        <span className="flex items-center gap-1.5 shrink-0">
          <span
            className={`w-1.5 h-1.5 rounded-full ${
              isCompiling ? 'bg-amber-400 animate-pulse' : errors > 0 ? 'bg-rose-500' : 'bg-emerald-400'
            }`}
          />
          <span className="text-zinc-300">{isCompiling ? 'Đang biên dịch…' : 'Sẵn sàng'}</span>
        </span>
        {SEP}
        <span className="text-zinc-300 shrink-0">{engineLabel(telemetry.engine)}</span>
        <span className="flex items-center gap-1 shrink-0" title={scope === 'focus' ? 'Chỉ biên dịch khối dưới con trỏ' : 'Biên dịch toàn bộ tài liệu'}>
          {scope === 'focus' ? <Flame size={11} className="text-amber-400" /> : <Layers size={11} className="text-zinc-500" />}
          {scope === 'focus' ? 'Khối' : 'Toàn bộ'}
        </span>
        {SEP}
        <span
          className="font-mono tabular-nums shrink-0"
          title={`Lúc ${telemetry.timestamp} · ${telemetry.passes} lượt chạy${telemetry.auxChanged ? ' · .aux thay đổi' : ''}`}
        >
          {telemetry.buildTimeMs} ms
          {telemetry.pageCount > 0 && <span className="text-zinc-500"> · {telemetry.pageCount} trang</span>}
        </span>
        <span
          className="flex items-center gap-1 shrink-0"
          title={
            telemetry.fmtHit
              ? 'Phần mở đầu nạp từ bản .fmt đã dựng sẵn (nhanh)'
              : 'Chưa có .fmt cho phần mở đầu này — lần biên dịch đầu sẽ chậm hơn'
          }
        >
          <Zap size={11} className={telemetry.fmtHit ? 'text-emerald-400' : 'text-zinc-600'} />
          <span className={telemetry.fmtHit ? 'text-emerald-400' : ''}>.fmt</span>
        </span>
      </div>

      <div className="flex items-center gap-2.5 shrink-0">
        <button
          onClick={onOpenDiagnostics}
          title="Mở bảng chẩn đoán (Ctrl+Shift+D)"
          className="flex items-center gap-2 px-1.5 h-[18px] rounded hover:bg-white/[0.06]"
        >
          {errors === 0 && warnings === 0 ? (
            <span className="flex items-center gap-1 text-emerald-400">
              <CheckCircle2 size={11} /> Không có lỗi
            </span>
          ) : (
            <>
              <span className={`flex items-center gap-1 ${errors ? 'text-rose-400 font-semibold' : 'text-zinc-500'}`}>
                <AlertCircle size={11} /> {errors} lỗi
              </span>
              <span className={`flex items-center gap-1 ${warnings ? 'text-amber-400' : 'text-zinc-500'}`}>
                <AlertTriangle size={11} /> {warnings} cảnh báo
              </span>
            </>
          )}
        </button>
        {SEP}
        <span className="font-mono text-zinc-500 truncate max-w-[200px]" title={activeFileName}>
          {activeFileName} : {cursorLine}
        </span>
      </div>
    </footer>
  );
};
