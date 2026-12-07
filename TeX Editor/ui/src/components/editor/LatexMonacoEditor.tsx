import React, { useEffect, useRef } from 'react';
import Editor from '@monaco-editor/react';
import type { Monaco, OnMount } from '@monaco-editor/react';
import type { editor, Position } from 'monaco-editor';
import type { ActiveFocusBlock, CompilationScope, LatexDiagnostic } from '../../types';
import { ALL_SNIPPETS } from '../../data/snippets';

let completionRegistered = false;

interface LatexMonacoEditorProps {
  value: string;
  onChange: (value: string) => void;
  diagnostics: LatexDiagnostic[];
  scope: CompilationScope;
  activeFocusBlock?: ActiveFocusBlock;
  onCursorChange: (line: number, column: number) => void;
  onForwardSearch: (line: number) => void;
  highlightedLine?: number;
}

export const LatexMonacoEditor: React.FC<LatexMonacoEditorProps> = ({
  value,
  onChange,
  diagnostics,
  scope,
  activeFocusBlock,
  onCursorChange,
  onForwardSearch,
  highlightedLine,
}) => {
  const editorRef = useRef<editor.IStandaloneCodeEditor | null>(null);
  const monacoRef = useRef<Monaco | null>(null);
  const decorationsCollectionRef = useRef<editor.IEditorDecorationsCollection | null>(null);

  const handleEditorMount: OnMount = (editorInstance, monacoInstance) => {
    editorRef.current = editorInstance;
    monacoRef.current = monacoInstance;

    // Define custom Obsidian Precision theme
    monacoInstance.editor.defineTheme('obsidian-dark', {
      base: 'vs-dark',
      inherit: true,
      rules: [
        { token: 'comment', foreground: '6A7282', fontStyle: 'italic' },
        { token: 'keyword', foreground: 'C084FC', fontStyle: 'bold' },
        { token: 'string', foreground: '34D399' },
        { token: 'number', foreground: 'FBBF24' },
        { token: 'tag', foreground: '60A5FA' },
        { token: 'delimiter', foreground: '94A3B8' },
      ],
      colors: {
        'editor.background': '#09090B',
        'editor.foreground': '#F4F4F5',
        'editor.lineHighlightBackground': '#18181B55',
        'editorCursor.foreground': '#6366F1',
        'editorWhitespace.foreground': '#27272A',
        'editorIndentGuide.background': '#18181B',
        'editorIndentGuide.activeBackground': '#3F3F46',
        'editorGutter.background': '#09090B',
        'editorLineNumber.foreground': '#52525B',
        'editorLineNumber.activeForeground': '#A1A1AA',
      },
    });

    monacoInstance.editor.setTheme('obsidian-dark');

    if (!completionRegistered) {
      completionRegistered = true;
      monacoInstance.languages.registerCompletionItemProvider('latex', {
        triggerCharacters: ['\\'],
        provideCompletionItems: (model: editor.ITextModel, position: Position) => {
          const word = model.getWordUntilPosition(position);
          const linePrefix = model.getLineContent(position.lineNumber).slice(0, position.column - 1);
          const hasLeadingBackslash = linePrefix.endsWith('\\' + word.word);
          const startColumn = hasLeadingBackslash ? word.startColumn - 1 : word.startColumn;
          const range = {
            startLineNumber: position.lineNumber,
            endLineNumber: position.lineNumber,
            startColumn,
            endColumn: word.endColumn,
          };
          return {
            suggestions: ALL_SNIPPETS.map((s) => ({
              label: s.hint,
              kind: monacoInstance.languages.CompletionItemKind.Snippet,
              detail: `[${s.group}] ${s.label}`,
              insertText: s.code,
              range,
            })),
          };
        },
      });
    }

    // Track cursor movement for Focus Block isolation and outline sync
    editorInstance.onDidChangeCursorPosition((e) => {
      onCursorChange(e.position.lineNumber, e.position.column);
    });

    // Support Cmd+Click / Alt+Click for forward SyncTeX search
    editorInstance.onMouseDown((e) => {
      if (e.event.metaKey || e.event.ctrlKey) {
        if (e.target.position) {
          onForwardSearch(e.target.position.lineNumber);
        }
      }
    });

    // Register Cmd+Shift+F command for forward search
    editorInstance.addCommand(
      monacoInstance.KeyMod.CtrlCmd | monacoInstance.KeyMod.Shift | monacoInstance.KeyCode.KeyF,
      () => {
        const pos = editorInstance.getPosition();
        if (pos) {
          onForwardSearch(pos.lineNumber);
        }
      }
    );
  };

  // Jump to line when requested (e.g. from SyncTeX inverse click or diagnostic click)
  useEffect(() => {
    if (highlightedLine && editorRef.current) {
      editorRef.current.revealLineInCenter(highlightedLine);
      editorRef.current.setPosition({ lineNumber: highlightedLine, column: 1 });
      editorRef.current.focus();
    }
  }, [highlightedLine]);

  // Update decorations for: Active Focus Block & Diagnostic Squiggles
  useEffect(() => {
    if (!editorRef.current || !monacoRef.current) return;

    const decorations: editor.IModelDeltaDecoration[] = [];

    // 1. Highlight Active Focus Block when in Focus Mode
    if (scope === 'focus' && activeFocusBlock) {
      decorations.push({
        range: new monacoRef.current.Range(
          activeFocusBlock.startLine,
          1,
          activeFocusBlock.endLine,
          1000
        ),
        options: {
          isWholeLine: true,
          className: 'bg-indigo-950/25 border-l-2 border-indigo-500',
          linesDecorationsClassName: 'bg-indigo-500/80',
          overviewRuler: {
            color: '#6366F1',
            position: monacoRef.current.editor.OverviewRulerLane.Left,
          },
        },
      });
    }

    // 2. Inline Diagnostic Lenses (Errors and Box Warnings)
    diagnostics.forEach((diag) => {
      if (!diag.line) return;

      const isError = diag.severity === 'error';
      const isBoxWarning = diag.category === 'box_warning';

      decorations.push({
        range: new monacoRef.current!.Range(diag.line, 1, diag.line, 1000),
        options: {
          isWholeLine: true,
          className: isError
            ? 'bg-rose-950/20 underline decoration-rose-500 decoration-wavy'
            : isBoxWarning
            ? 'bg-amber-950/20 underline decoration-amber-500 decoration-wavy'
            : 'bg-blue-950/20',
          glyphMarginClassName: isError
            ? 'text-rose-400 font-bold'
            : isBoxWarning
            ? 'text-amber-400 font-bold'
            : 'text-blue-400',
          hoverMessage: {
            value: `**${isError ? 'TeX Live Error' : 'LaTeX Warning'}:** ${diag.message}\n\n${
              diag.help ? `*Note:* ${diag.help}` : ''
            }`,
          },
          overviewRuler: {
            color: isError ? '#EF4444' : '#F59E0B',
            position: monacoRef.current!.editor.OverviewRulerLane.Right,
          },
        },
      });
    });

    // 3. Highlighted Line pulse (e.g. from SyncTeX inverse jump)
    if (highlightedLine) {
      decorations.push({
        range: new monacoRef.current.Range(highlightedLine, 1, highlightedLine, 1000),
        options: {
          isWholeLine: true,
          className: 'bg-indigo-500/20 border-l-4 border-indigo-400',
        },
      });
    }

    if (decorationsCollectionRef.current) {
      decorationsCollectionRef.current.set(decorations);
    } else {
      decorationsCollectionRef.current = editorRef.current.createDecorationsCollection(decorations);
    }
  }, [diagnostics, scope, activeFocusBlock, highlightedLine]);

  return (
    <div className="relative w-full h-full bg-surface-base overflow-hidden flex flex-col">
      {/* Scope banner indicator */}
      {scope === 'focus' && activeFocusBlock && (
        <div className="h-6 bg-indigo-500/10 border-b border-indigo-500/20 px-3 flex items-center justify-between text-[11px] text-indigo-300 font-mono z-10 shrink-0">
          <div className="flex items-center gap-1.5">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-ping" />
            <span>
              ⚡ Focus Mode Active: {activeFocusBlock.label || activeFocusBlock.kind} (lines {activeFocusBlock.startLine}-{activeFocusBlock.endLine})
            </span>
          </div>
          <span className="text-[10px] text-indigo-400/80">Sub-40ms incremental compiler isolated</span>
        </div>
      )}

      {/* Monaco Editor Container */}
      <div className="flex-1 w-full h-full">
        <Editor
          height="100%"
          language="latex"
          value={value}
          onChange={(val) => onChange(val || '')}
          onMount={handleEditorMount}
          options={{
            fontFamily: 'JetBrains Mono, Fira Code, monospace',
            fontSize: 13,
            lineHeight: 21,
            tabSize: 2,
            minimap: { enabled: false },
            scrollBeyondLastLine: false,
            smoothScrolling: true,
            cursorBlinking: 'smooth',
            cursorSmoothCaretAnimation: 'on',
            renderWhitespace: 'none',
            wordWrap: 'on',
            padding: { top: 12, bottom: 24 },
            glyphMargin: true,
            folding: true,
            bracketPairColorization: { enabled: true },
          }}
        />
      </div>
    </div>
  );
};
