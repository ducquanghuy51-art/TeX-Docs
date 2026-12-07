% tc-book-demo.cls — Lớp thiết kế sách mẫu minh họa cầu nối class-sync (design-015)
% Hỗ trợ 3 tùy chọn phong cách: [sgk] (mặc định), [ruby], [bw]
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{tc-book-demo}[2026/12/02 v1.0.0 Demo Book Class with design-015 class-sync tokens]

\def\tcbookstyle{sgk}
\DeclareOption{sgk}{\def\tcbookstyle{sgk}}
\DeclareOption{ruby}{\def\tcbookstyle{ruby}}
\DeclareOption{bw}{\def\tcbookstyle{bw}}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{article}}
\ProcessOptions\relax

\LoadClass[11pt,a4paper]{article}
\RequirePackage[a4paper,margin=2cm]{geometry}
\RequirePackage{amsmath,amssymb}
\RequirePackage{xcolor}
\RequirePackage{expl3}

% Khai báo Layer 1 Semantic Tokens theo phong cách cuốn sách
\ExplSyntaxOn
\str_case:VnF \tcbookstyle
  {
    { ruby }
      {
        \definecolor{tcCanvas}{HTML}{FFF8F6}
        \definecolor{tcInk}{HTML}{3B0764}
        \definecolor{tcPrimary}{HTML}{BE123C}
        \definecolor{tcSecondary}{HTML}{0F766E}
        \definecolor{tcAccent}{HTML}{B45309}
        \definecolor{tcHighlight}{HTML}{FECDD3}
        \definecolor{tcMuted}{HTML}{64748B}
        \definecolor{tcAxis}{HTML}{4C0519}
        \definecolor{tcGrid}{HTML}{FDE68A}
        \newcommand{\tcClassBWMode}{false}
        \newcommand{\tcClassLineWidth}{1.0pt}
      }
    { bw }
      {
        \definecolor{tcCanvas}{HTML}{FFFFFF}
        \definecolor{tcInk}{HTML}{000000}
        \definecolor{tcPrimary}{HTML}{000000}
        \definecolor{tcSecondary}{HTML}{404040}
        \definecolor{tcAccent}{HTML}{000000}
        \definecolor{tcHighlight}{HTML}{D4D4D4}
        \definecolor{tcMuted}{HTML}{737373}
        \definecolor{tcAxis}{HTML}{000000}
        \definecolor{tcGrid}{HTML}{E5E5E5}
        \newcommand{\tcClassBWMode}{true}
        \newcommand{\tcClassLineWidth}{0.95pt}
      }
  }
  {
    \definecolor{tcCanvas}{HTML}{FFFFFF}
    \definecolor{tcInk}{HTML}{111827}
    \definecolor{tcPrimary}{HTML}{1D4ED8}
    \definecolor{tcSecondary}{HTML}{DC2626}
    \definecolor{tcAccent}{HTML}{0F766E}
    \definecolor{tcHighlight}{HTML}{93C5FD}
    \definecolor{tcMuted}{HTML}{64748B}
    \definecolor{tcAxis}{HTML}{1E293B}
    \definecolor{tcGrid}{HTML}{E2E8F0}
    \newcommand{\tcClassBWMode}{false}
    \newcommand{\tcClassLineWidth}{0.9pt}
  }
\ExplSyntaxOff

\newcommand{\tcClassLabelFont}{\small\sffamily}
\newcommand{\tcClassThemeActive}{true}

\endinput
