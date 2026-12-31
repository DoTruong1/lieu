" Liễu (Willow) — nền mực xanh nước, chữ màu lá. Tự đổi theo &background (dark: Liễu, light: Liễu Sáng)
if has('nvim') | runtime colors/lieu.lua | finish | endif
hi clear
if exists('syntax_on') | syntax reset | endif
let g:colors_name = 'lieu'
if has('termguicolors') | set termguicolors | endif

let s:dark = {'bg': '#141c1f', 'panel': '#1a2427', 'chrome': '#11181a', 'sel': '#2c3d46', 'sel2': '#23313a', 'border': '#26343a', 'faint': '#34474a', 'lnr': '#606c6a', 'fg': '#d2dcd6', 'fgHi': '#e4ebe7', 'muted': '#9fb0aa', 'comment': '#7e908b', 'blue': '#7ab2dc', 'green': '#81cdac', 'lime': '#d2d88a', 'teal': '#79c2c0', 'sand': '#dfb490', 'peri': '#c5a9e6', 'yellow': '#e9c260', 'red': '#e18885', 'sig': '#7ae4aa', 'dAdd': '#1f3329', 'dChg': '#1c2c38', 'dDel': '#2e2224', 'dTxt': '#28405a'}
let s:light = {'bg': '#edf2ef', 'panel': '#e1e9e5', 'chrome': '#e4ebe7', 'sel': '#c3d9d1', 'sel2': '#d0e0d9', 'border': '#c8d4cf', 'faint': '#aebcb6', 'lnr': '#7e8985', 'fg': '#1f2e2c', 'fgHi': '#132020', 'muted': '#4d605b', 'comment': '#5c6d66', 'blue': '#1c699a', 'green': '#007a56', 'lime': '#6b6f00', 'teal': '#1f7471', 'sand': '#8d5d30', 'peri': '#725196', 'yellow': '#8e6000', 'red': '#aa4144', 'sig': '#007d3c', 'dAdd': '#d3eadb', 'dChg': '#d5e3ee', 'dDel': '#f3d9d7', 'dTxt': '#b7d2e8'}
let s:c = &background ==# 'light' ? s:light : s:dark

function! s:hi(group, fg, bg, attr) abort
  exec 'hi ' . a:group . ' guifg=' . a:fg . ' guibg=' . a:bg . ' gui=' . a:attr . ' cterm=' . a:attr
endfunction

call s:hi('Cursor',       s:c.bg, s:c.sig, 'NONE')
call s:hi('Normal',       s:c.fg, s:c.bg, 'NONE')
call s:hi('NormalFloat',  s:c.fg, s:c.panel, 'NONE')
call s:hi('CursorLine',   'NONE',    s:c.panel, 'NONE')
call s:hi('CursorColumn', 'NONE',    s:c.panel, 'NONE')
call s:hi('ColorColumn',  'NONE',    s:c.panel, 'NONE')
call s:hi('LineNr',       s:c.lnr, 'NONE',    'NONE')
call s:hi('CursorLineNr', s:c.muted, s:c.panel, 'NONE')
call s:hi('SignColumn',   'NONE',    s:c.bg, 'NONE')
call s:hi('VertSplit',    s:c.border, s:c.bg, 'NONE')
call s:hi('WinSeparator', s:c.border, s:c.bg, 'NONE')
call s:hi('StatusLine',   s:c.fg, s:c.panel, 'NONE')
call s:hi('StatusLineNC', s:c.comment, s:c.chrome, 'NONE')
call s:hi('TabLine',      s:c.comment, s:c.chrome, 'NONE')
call s:hi('TabLineSel',   s:c.fg, s:c.bg, 'bold')
call s:hi('TabLineFill',  'NONE',    s:c.chrome, 'NONE')
call s:hi('Visual',       'NONE',    s:c.sel, 'NONE')
call s:hi('Search',       s:c.bg, s:c.yellow, 'NONE')
call s:hi('IncSearch',    s:c.bg, s:c.sig, 'NONE')
call s:hi('MatchParen',   s:c.green, s:c.sel2, 'bold')
call s:hi('Pmenu',        s:c.fg, s:c.panel, 'NONE')
call s:hi('PmenuSel',     s:c.fgHi, s:c.sel, 'NONE')
call s:hi('PmenuSbar',    'NONE',    s:c.panel, 'NONE')
call s:hi('PmenuThumb',   'NONE',    s:c.lnr, 'NONE')
call s:hi('Folded',       s:c.comment, s:c.panel, 'NONE')
call s:hi('NonText',      s:c.faint, 'NONE',    'NONE')
call s:hi('SpecialKey',   s:c.faint, 'NONE',    'NONE')
call s:hi('Directory',    s:c.blue, 'NONE',    'NONE')
call s:hi('Title',        s:c.green, 'NONE',    'bold')
call s:hi('ErrorMsg',     s:c.red, 'NONE',    'NONE')
call s:hi('WarningMsg',   s:c.yellow, 'NONE',    'NONE')
call s:hi('MoreMsg',      s:c.green, 'NONE',    'NONE')
call s:hi('Question',     s:c.green, 'NONE',    'NONE')

call s:hi('Comment',      s:c.comment, 'NONE',    'NONE')
call s:hi('Constant',     s:c.peri, 'NONE',    'NONE')
call s:hi('String',       s:c.lime, 'NONE',    'NONE')
call s:hi('Character',    s:c.lime, 'NONE',    'NONE')
call s:hi('Number',       s:c.peri, 'NONE',    'NONE')
call s:hi('Boolean',      s:c.peri, 'NONE',    'NONE')
call s:hi('Identifier',   s:c.fg, 'NONE',    'NONE')
call s:hi('Function',     s:c.green, 'NONE',    'NONE')
call s:hi('Statement',    s:c.blue, 'NONE',    'NONE')
call s:hi('Keyword',      s:c.blue, 'NONE',    'NONE')
call s:hi('Operator',     s:c.muted, 'NONE',    'NONE')
call s:hi('PreProc',      s:c.blue, 'NONE',    'NONE')
call s:hi('Type',         s:c.sand, 'NONE',    'NONE')
call s:hi('Special',      s:c.teal, 'NONE',    'NONE')
call s:hi('Delimiter',    s:c.muted, 'NONE',    'NONE')
call s:hi('Underlined',   s:c.blue, 'NONE',    'underline')
call s:hi('Error',        s:c.red, 'NONE',    'bold')
call s:hi('Todo',         s:c.yellow, 'NONE',    'bold')

call s:hi('DiffAdd',      'NONE',    s:c.dAdd, 'NONE')
call s:hi('DiffChange',   'NONE',    s:c.dChg, 'NONE')
call s:hi('DiffDelete',   s:c.red, s:c.dDel, 'NONE')
call s:hi('DiffText',     'NONE',    s:c.dTxt, 'NONE')
call s:hi('SpellBad',     'NONE',    'NONE',    'undercurl')

unlet s:c
