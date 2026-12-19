%% tsbook.cls -- the only entry point: options, engine check, load order.
\NeedsTeXFormat{LaTeX2e}[2023-11-01]
\ProvidesExplClass{tsbook}{2026-12-19}{1.0.0}{Unified book class}

\msg_new:nnn { tsbook/cls } { engine } { tsbook~needs~LuaLaTeX.~Compile~with~lualatex. }
\msg_new:nnn { tsbook/cls } { option }
  { Unknown~class~option~'\l_keys_key_str'.~See~the~option~table~of~tsbook. }
\msg_new:nnn { tsbook/cls } { value } { Unknown~value~'#2'~for~class~option~'#1'. }
\msg_new:nnn { tsbook/cls } { style } { Style~'#1'~not~found~(tsstyle-#1.sty). }
\sys_if_engine_luatex:F { \msg_critical:nn { tsbook/cls } { engine } }

\str_new:N \g_tsbook_style_str
\str_new:N \g_tsbook_mode_str
\str_new:N \g_tsbook_color_str
\str_new:N \g_tsbook_lang_str
\str_new:N \g_tsbook_solutions_str
\str_new:N \g_tsbook_paper_str
\bool_new:N \g_tsbook_draft_bool
\clist_new:N \g_tsbook_compute_clist

\cs_new_protected:Npn \__tsbook_cls_choice:nn #1#2
  {
    \keys_define:nn { tsbook/cls }
      {
        #1 .choices:nn = { #2 }
          { \str_gset_eq:cN { g_tsbook_ #1 _str } \l_keys_choice_tl } ,
        #1 / unknown .code:n = { \msg_error:nnnn { tsbook/cls } { value } {#1} {##1} } ,
      }
  }
\__tsbook_cls_choice:nn { mode }      { screen , print }
\__tsbook_cls_choice:nn { color }     { color , gray }
\__tsbook_cls_choice:nn { lang }      { vi , en }
\__tsbook_cls_choice:nn { solutions } { inline , end , hide }
\__tsbook_cls_choice:nn { paper }     { a4 , b5 , 17x24 }
\keys_define:nn { tsbook/cls }
  {
    style .code:n = { \str_gset:Ne \g_tsbook_style_str {#1} } ,
    style .initial:n = plain ,
    draft .bool_gset:N = \g_tsbook_draft_bool ,
    compute .clist_gset:N = \g_tsbook_compute_clist ,
    mode .initial:n = screen ,
    color .initial:n = color ,
    lang .initial:n = vi ,
    solutions .initial:n = inline ,
    unknown .code:n = { \msg_error:nn { tsbook/cls } { option } } ,
  }
\ProcessKeyOptions [ tsbook/cls ]

\LoadClass [ 11pt , twoside , openany ] { book }
\RequirePackage { tsbook-api }
\RequirePackage { tsbook-tokens }
\RequirePackage { tsbook-fonts }
\RequirePackage { tsbook-lang }
\RequirePackage { tsbook-layout }
\RequirePackage { tsbook-headings }
\RequirePackage { tsbook-boxes }
\RequirePackage { tsbook-exercises }
\RequirePackage { tsbook-margin }
\RequirePackage { tsbook-floats }
\RequirePackage { tsbook-math }
\RequirePackage { tsbook-toc }
\RequirePackage { tsbook-index }
\RequirePackage { tsbook-frontmatter }
\file_if_exist:nF { tsstyle- \g_tsbook_style_str .sty }
  { \msg_critical:nne { tsbook/cls } { style } { \g_tsbook_style_str } }
\exp_args:Ne \RequirePackage { tsstyle- \str_use:N \g_tsbook_style_str }
\RequirePackage { tsbook-a11y }
\RequirePackage { tsbook-compute }
