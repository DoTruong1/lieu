#!/usr/bin/env python3
"""Sinh lieu-light (VS Code) từ lieu-dark, map từng màu đúng MỘT lần.

Bảng chuyển tối → sáng lấy từ palette.json (cùng vai trò ở hai bản), cộng vài màu
phụ chỉ VS Code dùng (EXTRA). Màu terminal lấy thẳng từ palette.json.
"""
import json, re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
pal = json.loads((root / 'palette.json').read_text())
D, Lp = pal['dark'], pal['light']

M = {D[k]: Lp[k] for k in D if k not in ('name', 'ansi') and isinstance(D[k], str)}
EXTRA = {  # màu phụ của VS Code không có trong palette.json
    '#1d2925': '#dae3d7', '#1f2b27': '#d6e0d4', '#2a3833': '#cbd5cc', '#5d7068': '#76877c', '#b0c4b5': '#3a4d3f',
    '#8cc3e2': '#2f6f99', '#9fe4ae': '#0a5c2a', '#a6e6e3': '#178a85', '#c3ccf2': '#7175b3',
    '#ffd977': '#a07200', '#f99e9b': '#be5454', '#a9b4e3': '#5b5f9c',
}
M.update(EXTRA)

d = json.loads((root / 'vscode/themes/lieu-dark-color-theme.json').read_text())


def conv(v):
    if not isinstance(v, str):
        return v
    m = re.fullmatch(r'(#[0-9a-f]{6})([0-9a-f]{2})?', v)
    if not m:
        return v
    if v == '#00000055':
        return '#00000022'
    return M.get(m.group(1), m.group(1)) + (m.group(2) or '')


def walk(o):
    if isinstance(o, dict):
        return {k: walk(v) for k, v in o.items()}
    if isinstance(o, list):
        return [walk(x) for x in o]
    return conv(o)


L = walk(d)
L['name'] = Lp['name']
L['type'] = 'light'
c = L['colors']
W = '#f6f8f4'  # nền widget sáng hơn editor
c.update({k: W for k in ['button.foreground', 'activityBarBadge.foreground', 'statusBarItem.remoteForeground',
                         'statusBar.debuggingForeground', 'editorWidget.background', 'editorSuggestWidget.background',
                         'editorHoverWidget.background', 'quickInput.background', 'notifications.background',
                         'input.background', 'dropdown.background']})
c['editor.lineHighlightBackground'] = Lp['bg_dim']
names = ['Black', 'Red', 'Green', 'Yellow', 'Blue', 'Magenta', 'Cyan', 'White']
for i, n in enumerate(names):
    c[f'terminal.ansi{n}'] = Lp['ansi'][i]
    c[f'terminal.ansiBright{n}'] = Lp['ansi'][i + 8]

# màu tối nào chưa có cặp sáng sẽ lọt sang bản sáng: báo để thêm vào EXTRA
dark_hex = set(re.findall(r'#[0-9a-f]{6}', json.dumps(d)))
missing = sorted(h for h in dark_hex if h not in M and h not in ('#000000', '#00000055'[:7]))
out = root / 'vscode/themes/lieu-light-color-theme.json'
out.write_text(json.dumps(L, ensure_ascii=False, indent=2) + '\n')
print(out.relative_to(root), '' if not missing else f'(chưa có cặp sáng: {", ".join(missing)})')
