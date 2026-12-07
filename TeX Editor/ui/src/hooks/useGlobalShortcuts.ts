import { useEffect } from 'react';

interface UseGlobalShortcutsOptions {
  disabled: boolean;
  onExportPdf: () => void;
  onToggleDiagnostics: () => void;
  onToggleCommandPalette: () => void;
  onToggleLibrary: () => void;
  onToggleSidebar: () => void;
  onCompileFull: () => void;
  onCompileFocus: () => void;
}

export function useGlobalShortcuts({
  disabled,
  onExportPdf,
  onToggleDiagnostics,
  onToggleCommandPalette,
  onToggleLibrary,
  onToggleSidebar,
  onCompileFull,
  onCompileFocus,
}: UseGlobalShortcutsOptions) {
  useEffect(() => {
    const handleGlobalKeyDown = (e: KeyboardEvent) => {
      const isCmd = e.metaKey || e.ctrlKey;
      const key = e.key.toLowerCase();
      // A full-screen view covers the editor; it handles its own keys (Esc asks before dropping unsaved edits).
      if (disabled) return;

      if (isCmd && e.shiftKey && key === 'e') {
        e.preventDefault();
        onExportPdf();
      } else if (isCmd && e.shiftKey && key === 'd') {
        e.preventDefault();
        onToggleDiagnostics();
      } else if (isCmd && key === 'k') {
        e.preventDefault();
        onToggleCommandPalette();
      } else if (isCmd && key === 'l') {
        e.preventDefault();
        onToggleLibrary();
      } else if (isCmd && key === 'b') {
        e.preventDefault();
        onToggleSidebar();
      } else if (isCmd && e.key === 'Enter') {
        e.preventDefault();
        onCompileFull();
      } else if (e.altKey && e.key === 'Enter') {
        e.preventDefault();
        onCompileFocus();
      }
    };

    window.addEventListener('keydown', handleGlobalKeyDown);
    return () => window.removeEventListener('keydown', handleGlobalKeyDown);
  }, [
    disabled,
    onExportPdf,
    onToggleDiagnostics,
    onToggleCommandPalette,
    onToggleLibrary,
    onToggleSidebar,
    onCompileFull,
    onCompileFocus,
  ]);
}
