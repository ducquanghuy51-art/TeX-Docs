# LuaLaTeX only; sources are found in src/, the core and the plain style.
$pdf_mode = 4;
ensure_path('TEXINPUTS', '../src//', '../../core/src//', '../../styles/plain/src//', '../../../core/src//');
ensure_path('LUAINPUTS', '../src//', '../../core/src//', '../../../core/src//');
