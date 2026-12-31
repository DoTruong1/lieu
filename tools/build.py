#!/usr/bin/env python3
"""Sinh theme cho mọi công cụ từ palette.json.

    tools/build.py

Tạo lại: ghostty/, wezterm/colors/, iterm2/, t3/, chrome*/manifest.json, khối bảng màu
trong colors/lieu.lua và colors/lieu.vim, và theme VS Code bản sáng (tools/gen-light.py).
Theme VS Code bản tối (vscode/themes/lieu-dark-color-theme.json) sửa tay.
"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAL = json.loads((ROOT / 'palette.json').read_text())
REPO_URL = 'https://github.com/DoTruong1/lieu'


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    print(rel)


def ghostty(v, c):
    lines = [f'# {c["name"]} — Liễu colorscheme, Ghostty-format palette ({REPO_URL})',
             f'background = {c["bg"][1:]}', f'foreground = {c["fg"][1:]}',
             f'cursor-color = {c["accent"][1:]}', f'cursor-text = {c["bg"][1:]}',
             f'selection-background = {c["sel"][1:]}', f'selection-foreground = {c["fg_hi"][1:]}']
    lines += [f'palette = {i}={col}' for i, col in enumerate(c['ansi'])]
    write(f'ghostty/{c["name"]}', '\n'.join(lines) + '\n')


def wezterm(v, c):
    q = lambda xs: '[' + ', '.join(f'"{x}"' for x in xs) + ']'
    write(f'wezterm/colors/{c["name"]}.toml', f'''# {c["name"]} — WezTerm color scheme ({REPO_URL})
[metadata]
name = "{c["name"]}"
origin_url = "{REPO_URL}"

[colors]
foreground = "{c["fg"]}"
background = "{c["bg"]}"
cursor_bg = "{c["accent"]}"
cursor_fg = "{c["bg"]}"
cursor_border = "{c["accent"]}"
selection_bg = "{c["sel"]}"
selection_fg = "{c["fg_hi"]}"
scrollbar_thumb = "{c["border"]}"
split = "{c["border"]}"
visual_bell = "{c["bg_dim"]}"
compose_cursor = "{c["warning"]}"
ansi = {q(c["ansi"][:8])}
brights = {q(c["ansi"][8:])}

[colors.tab_bar]
background = "{c["bg_deep"]}"
inactive_tab_edge = "{c["border"]}"

[colors.tab_bar.active_tab]
bg_color = "{c["bg"]}"
fg_color = "{c["fg_hi"]}"
intensity = "Bold"

[colors.tab_bar.inactive_tab]
bg_color = "{c["bg_deep"]}"
fg_color = "{c["muted"]}"

[colors.tab_bar.inactive_tab_hover]
bg_color = "{c["sel"]}"
fg_color = "{c["fg"]}"

[colors.tab_bar.new_tab]
bg_color = "{c["bg_deep"]}"
fg_color = "{c["comment"]}"

[colors.tab_bar.new_tab_hover]
bg_color = "{c["sel"]}"
fg_color = "{c["accent"]}"
''')


def chrome(v, c):
    rgb = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    dark = v == 'dark'
    frame = '#080d0b' if dark else '#c6d3c8'
    toolbar = '#2a3b35' if dark else '#fbfcfa'
    path = 'chrome/manifest.json' if dark else 'chrome-light/manifest.json'
    old = json.loads((ROOT / path).read_text())
    colors = {
        'frame': frame, 'frame_inactive': c['bg_deep'], 'frame_incognito': frame, 'frame_incognito_inactive': c['bg_deep'],
        'background_tab': frame, 'background_tab_inactive': c['bg_deep'],
        'toolbar': toolbar, 'toolbar_text': c['fg_hi'], 'toolbar_button_icon': c['fg2'], 'toolbar_button_icon_hover': c['fg_hi'],
        # tab đang chọn: chữ sáng nhất; tab khác: mờ đi; cửa sổ không focus: mờ hơn nữa
        'tab_text': '#f0f7f1' if dark else '#0c1a10',
        'tab_background_text': c['comment'] if dark else '#56675d',
        'tab_background_text_inactive': c['lnr'] if dark else c['subtle'],
        'tab_text_incognito': '#f0f7f1' if dark else '#0c1a10', 'tab_background_text_incognito': c['comment'] if dark else '#56675d',
        'bookmark_text': c['fg2'], 'omnibox_background': c['bg'] if dark else c['bg_dim'], 'omnibox_text': c['fg_hi'],
        'ntp_background': c['bg'], 'ntp_text': c['fg'], 'ntp_link': c['accent'], 'ntp_header': toolbar, 'button_background': toolbar,
    }
    old['theme']['colors'] = {k: rgb(h) for k, h in colors.items()}
    write(path, json.dumps(old, ensure_ascii=False, indent=2) + '\n')


def lua_table(c):
    keys = [('bg', 'bg'), ('bg_dim', 'bg_dim'), ('bg_deep', 'bg_deep'), ('panel', 'panel'), ('sel', 'sel'), ('sel2', 'sel2'),
            ('border', 'border'), ('faint', 'faint'), ('lnr', 'lnr'), ('fg', 'fg'), ('fg_hi', 'fg_hi'), ('fg2', 'fg2'),
            ('muted', 'muted'), ('comment', 'comment'), ('subtle', 'subtle'),
            ('blue', 'keyword'), ('green', 'function'), ('lime', 'string'), ('sand', 'type'), ('num', 'number'), ('jade', 'number'),
            ('yellow', 'warning'), ('red', 'error'), ('sig', 'accent'),
            ('diff_add', 'diff_add'), ('diff_chg', 'diff_change'), ('diff_del', 'diff_delete'), ('diff_txt', 'diff_text')]
    body = ', '.join(f"{k} = '{c[src]}'" for k, src in keys)
    term = ', '.join(f"'{x}'" for x in c['ansi'])
    return f'{{ {body},\n    term = {{ {term} }} }}'


def nvim():
    p = ROOT / 'colors/lieu.lua'
    s = p.read_text()
    block = ('local palettes = {\n'
             f'  dark = {lua_table(PAL["dark"])},\n'
             f'  light = {lua_table(PAL["light"])},\n'
             '}\n')
    s, n = re.subn(r'local palettes = \{.*?\n\}\n', lambda m: block, s, count=1, flags=re.S)
    assert n == 1, 'không tìm thấy khối palettes trong lieu.lua'
    write('colors/lieu.lua', s)


def vim():
    p = ROOT / 'colors/lieu.vim'
    s = p.read_text()
    def d(c):
        m = {'bg': c['bg'], 'panel': c['panel'], 'chrome': c['bg_dim'], 'sel': c['sel'], 'sel2': c['sel2'], 'border': c['border'],
             'faint': c['faint'], 'lnr': c['lnr'], 'fg': c['fg'], 'fgHi': c['fg_hi'], 'muted': c['muted'], 'comment': c['comment'],
             'blue': c['keyword'], 'green': c['function'], 'lime': c['string'], 'jade': c['number'], 'sand': c['type'],
             'num': c['number'], 'yellow': c['warning'], 'red': c['error'], 'sig': c['accent'],
             'dAdd': c['diff_add'], 'dChg': c['diff_change'], 'dDel': c['diff_delete'], 'dTxt': c['diff_text']}
        return '{' + ', '.join(f"'{k}': '{v}'" for k, v in m.items()) + '}'
    s, n1 = re.subn(r"^let s:dark = \{.*\}$", lambda m: 'let s:dark = ' + d(PAL['dark']), s, flags=re.M)
    s, n2 = re.subn(r"^let s:light = \{.*\}$", lambda m: 'let s:light = ' + d(PAL['light']), s, flags=re.M)
    assert n1 == n2 == 1, 'không tìm thấy s:dark / s:light trong lieu.vim'
    p.write_text(s)
    print('colors/lieu.vim')


if __name__ == '__main__':
    for v in ('dark', 'light'):
        ghostty(v, PAL[v]); wezterm(v, PAL[v]); chrome(v, PAL[v])
    nvim(); vim()
    for script in ('gen-iterm.py', 'gen-light.py', 'gen-t3.py'):
        subprocess.run([sys.executable, str(ROOT / 'tools' / script)], check=True)
