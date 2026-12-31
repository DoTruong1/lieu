#!/usr/bin/env python3
"""Sinh lieu-light (VS Code) từ lieu-dark: map từng màu đúng MỘT lần."""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((root/'vscode/themes/lieu-dark-color-theme.json').read_text())
M = {'#141c1f':'#edf2ef','#11181a':'#e4ebe7','#1a2427':'#e1e9e5','#1d292d':'#d9e3de','#1f2b2e':'#d5dfda','#23313a':'#d0e0d9','#26343a':'#c8d4cf',
'#2a383b':'#c9d3ce','#2c3d46':'#c3d9d1','#34474a':'#aebcb6','#606c6a':'#7e8985','#5f716d':'#76877f','#6b7d79':'#66776f','#7e908b':'#5c6d66',
'#9fb0aa':'#4d605b','#b5c2bc':'#3a4b47','#c2ccc7':'#2f403c','#d2dcd6':'#1f2e2c','#e4ebe7':'#132020',
'#7ab2dc':'#1c699a','#90c8f4':'#317bad','#81cdac':'#007a56','#97e4c2':'#1b8c67','#7ae4aa':'#007d3c','#d2d88a':'#6b6f00','#dfb490':'#8d5d30',
'#79c2c0':'#1f7471','#97d4d2':'#2a8a86','#c5a9e6':'#725196','#dbbffe':'#8462a9','#e9c260':'#8e6000','#ffd977':'#a07200','#e18885':'#aa4144','#f99e9b':'#be5454'}
def conv(v):
    if not isinstance(v, str): return v
    m = re.fullmatch(r'(#[0-9a-f]{6})([0-9a-f]{2})?', v)
    if not m: return v
    if v == '#00000055': return '#00000022'
    return M.get(m.group(1), m.group(1)) + (m.group(2) or '')
def walk(o):
    if isinstance(o, dict): return {k: walk(v) for k, v in o.items()}
    if isinstance(o, list): return [walk(x) for x in o]
    return conv(o)
L = walk(d); L['name'] = 'lieu-light'; L['type'] = 'light'
W = '#f5f8f6'
L['colors'].update({k: W for k in ['button.foreground','activityBarBadge.foreground','statusBarItem.remoteForeground','statusBar.debuggingForeground',
  'editorWidget.background','editorSuggestWidget.background','editorHoverWidget.background','quickInput.background','notifications.background',
  'input.background','dropdown.background']})
L['colors'].update({'editor.lineHighlightBackground':'#e4ebe7','terminal.ansiBlack':'#1f2e2c','terminal.ansiWhite':'#c9d3ce',
  'terminal.ansiBrightBlack':'#5c6d66','terminal.ansiBrightWhite':'#f7faf8','button.hoverBackground':'#006a4a','editorInlayHint.background':'#e1e9e5'})
(root/'vscode/themes/lieu-light-color-theme.json').write_text(json.dumps(L, ensure_ascii=False, indent=2))
c = L['colors']
print({k: c[k] for k in ['editor.background','sideBar.background','activityBar.background','titleBar.activeBackground','panel.background','statusBar.background','tab.inactiveBackground','list.activeSelectionForeground']})
