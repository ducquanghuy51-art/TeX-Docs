import type {
  ActiveFocusBlock,
  DocumentOutlineItem,
  IncludedFileInfo,
  OutlineItemKind,
  PackageInfo,
} from '../../types';

export function parseOutline(
  sourceText: string,
  allFiles?: Record<string, string>,
  rootFileName: string = 'document.tex'
): {
  outline: DocumentOutlineItem[];
  packages: PackageInfo[];
  macros: string[];
  includedFiles: IncludedFileInfo[];
} {
  const lines = sourceText.split('\n');
  const outline: DocumentOutlineItem[] = [];
  const packages: PackageInfo[] = [];
  const macros: string[] = [];
  const includedFiles: IncludedFileInfo[] = [];

  lines.forEach((line, idx) => {
    const lineNum = idx + 1;
    const trimmed = line.trim();
    if (trimmed.startsWith('%')) return;

    // Extract parts
    const partMatch = trimmed.match(/\\part\*?\{([^}]+)\}/);
    if (partMatch) {
      outline.push({
        id: `part-${lineNum}`,
        title: `Phần: ${partMatch[1]}`,
        line: lineNum,
        level: 0,
        kind: 'part',
        fileName: rootFileName,
      });
    }

    // Extract chapters
    const chapMatch = trimmed.match(/\\chapter\*?\{([^}]+)\}/);
    if (chapMatch) {
      outline.push({
        id: `chap-${lineNum}`,
        title: chapMatch[1],
        line: lineNum,
        level: 1,
        kind: 'chapter',
        fileName: rootFileName,
      });
    }

    // Extract sections, subsections, subsubsections
    const secMatch = trimmed.match(/\\(section|subsection|subsubsection)\*?\{([^}]+)\}/);
    if (secMatch) {
      const level = secMatch[1] === 'section' ? 2 : secMatch[1] === 'subsection' ? 3 : 4;
      outline.push({
        id: `sec-${lineNum}`,
        title: secMatch[2],
        line: lineNum,
        level,
        kind: secMatch[1] as OutlineItemKind,
        fileName: rootFileName,
      });
    }

    // Extract included / linked files (\include{...}, \input{...}, \subfile{...}, \import{...})
    const includeMatch = trimmed.match(/\\include\{([^}]+)\}/);
    const inputMatch = trimmed.match(/\\input\{([^}]+)\}/);
    const subfileMatch = trimmed.match(/\\subfile\{([^}]+)\}/);
    const importMatch = trimmed.match(/\\(?:sub)?import\{([^}]+)\}\{([^}]+)\}/);

    if (includeMatch || inputMatch || subfileMatch || importMatch) {
      let rawTarget = '';
      let cmd: 'include' | 'input' | 'subfile' | 'import' = 'include';
      if (includeMatch) {
        rawTarget = includeMatch[1].trim();
        cmd = 'include';
      } else if (inputMatch) {
        rawTarget = inputMatch[1].trim();
        cmd = 'input';
      } else if (subfileMatch) {
        rawTarget = subfileMatch[1].trim();
        cmd = 'subfile';
      } else if (importMatch) {
        rawTarget = `${importMatch[1].trim()}${importMatch[2].trim()}`;
        cmd = 'import';
      }

      const normFileName = rawTarget.endsWith('.tex') ? rawTarget : `${rawTarget}.tex`;
      const fileId = `file-${lineNum}-${normFileName}`;

      const subContent = allFiles ? (allFiles[normFileName] || allFiles[rawTarget]) : undefined;
      const isLoaded = subContent !== undefined;

      // Insert File Link Header into outline
      outline.push({
        id: fileId,
        title: normFileName,
        line: lineNum,
        level: 1,
        kind: 'file',
        fileName: rootFileName,
        command: `\\${cmd}{${rawTarget}}`,
      });

      let subItemCount = 0;
      let detectedChapterTitle: string | undefined = undefined;

      // Recursively inspect sections inside the linked subfile if available
      if (subContent) {
        const subLines = subContent.split('\n');
        subLines.forEach((sLine, sIdx) => {
          const sLineNum = sIdx + 1;
          const sTrimmed = sLine.trim();
          if (sTrimmed.startsWith('%')) return;

          const sChap = sTrimmed.match(/\\chapter\*?\{([^}]+)\}/);
          if (sChap) {
            subItemCount++;
            if (!detectedChapterTitle) detectedChapterTitle = sChap[1];
            outline.push({
              id: `${fileId}-chap-${sLineNum}`,
              title: sChap[1],
              line: sLineNum,
              level: 2,
              kind: 'chapter',
              fileName: normFileName,
            });
          }

          const sSec = sTrimmed.match(/\\(section|subsection|subsubsection)\*?\{([^}]+)\}/);
          if (sSec) {
            subItemCount++;
            if (!detectedChapterTitle) detectedChapterTitle = sSec[2];
            const sLevel = sSec[1] === 'section' ? 3 : sSec[1] === 'subsection' ? 4 : 5;
            outline.push({
              id: `${fileId}-sec-${sLineNum}`,
              title: sSec[2],
              line: sLineNum,
              level: sLevel,
              kind: sSec[1] as OutlineItemKind,
              fileName: normFileName,
            });
          }

          if (sTrimmed.includes('\\begin{tikzpicture}')) {
            subItemCount++;
            if (!detectedChapterTitle) detectedChapterTitle = 'TikZ Sơ đồ hình vẽ';
            outline.push({
              id: `${fileId}-tikz-${sLineNum}`,
              title: 'TikZ Illustration',
              line: sLineNum,
              level: 4,
              kind: 'tikz',
              fileName: normFileName,
            });
          }
        });
      }

      includedFiles.push({
        id: fileId,
        fileName: normFileName,
        rawTarget,
        command: cmd,
        line: lineNum,
        chapterTitle: detectedChapterTitle,
        isLoaded,
        itemCount: subItemCount,
      });
    }

    // Extract exam questions: \begin{ex}, \begin{problem}, "Câu 1", "Bài 1"
    const examMatch = trimmed.match(/\\begin\{(ex|problem|cau|bai)\}/i) || trimmed.match(/\\textbf\{(Câu|Bài)\s*(\d+)[^}]*\}/i);
    if (examMatch) {
      outline.push({
        id: `prob-${lineNum}`,
        title: examMatch[0].replace(/\\(begin\{|textbf\{)/, '').replace(/\}?$/, ''),
        line: lineNum,
        level: 2,
        kind: 'problem',
        fileName: rootFileName,
      });
    }

    // Extract TikZ graphics
    if (trimmed.includes('\\begin{tikzpicture}')) {
      outline.push({
        id: `tikz-${lineNum}`,
        title: 'TikZ Illustration',
        line: lineNum,
        level: 3,
        kind: 'tikz',
        fileName: rootFileName,
      });
    }

    // Extract tcolorbox
    if (trimmed.includes('\\begin{tcolorbox}')) {
      const boxTitle = trimmed.match(/title=([^,\]]+)/);
      outline.push({
        id: `box-${lineNum}`,
        title: boxTitle ? boxTitle[1] : 'Color Box Callout',
        line: lineNum,
        level: 3,
        kind: 'box',
        fileName: rootFileName,
      });
    }

    // Extract packages
    const pkgMatch = trimmed.match(/\\usepackage(?:\[[^\]]*\])?\{([^}]+)\}/);
    if (pkgMatch) {
      const pkgs = pkgMatch[1].split(',').map((p) => p.trim());
      pkgs.forEach((p) => {
        packages.push({ name: p, line: lineNum });
      });
    }

    // Extract custom macros
    const macroMatch = trimmed.match(/\\(?:re)?newcommand\*?\{(\\?[a-zA-Z]+)\}/);
    if (macroMatch) {
      macros.push(macroMatch[1]);
    }
  });

  return { outline, packages, macros, includedFiles };
}

/**
 * Extracts active block under cursor for Focus Mode.
 */

export function findActiveBlock(sourceText: string, cursorLine: number): ActiveFocusBlock {
  const lines = sourceText.split('\n');
  const targetIdx = Math.max(0, Math.min(cursorLine - 1, lines.length - 1));

  // 1. Check enclosing environment: \begin{...} ... \end{...}
  const stack: { line: number; name: string }[] = [];
  let matchedEnv: { start: number; end: number; name: string } | null = null;

  lines.forEach((line, idx) => {
    const trimmed = line.trim();
    if (trimmed.startsWith('%')) return;

    const beginMatch = line.match(/\\begin\{([a-zA-Z*0-9]+)\}/);
    if (beginMatch && beginMatch[1] !== 'document') {
      stack.push({ line: idx, name: beginMatch[1] });
    }

    const endMatch = line.match(/\\end\{([a-zA-Z*0-9]+)\}/);
    if (endMatch && endMatch[1] !== 'document') {
      const found = stack.pop();
      if (found && found.name === endMatch[1]) {
        if (targetIdx >= found.line && targetIdx <= idx) {
          matchedEnv = { start: found.line, end: idx, name: found.name };
        }
      }
    }
  });

  if (matchedEnv) {
    const { start, end, name } = matchedEnv;
    return {
      kind: 'environment',
      startLine: start + 1,
      endLine: end + 1,
      content: lines.slice(start, end + 1).join('\n'),
      label: name,
    };
  }

  // 2. Fallback paragraph
  let start = targetIdx;
  while (start > 0 && lines[start - 1].trim() !== '') {
    start--;
  }
  let end = targetIdx;
  while (end < lines.length - 1 && lines[end + 1].trim() !== '') {
    end++;
  }

  return {
    kind: 'paragraph',
    startLine: start + 1,
    endLine: end + 1,
    content: lines.slice(start, end + 1).join('\n'),
  };
}
