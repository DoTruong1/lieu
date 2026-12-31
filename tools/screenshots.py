#!/usr/bin/env python3
"""Dựng ảnh minh hoạ cho README vào assets/ bằng Chrome headless.

    tools/screenshots.py            # cần Google Chrome (hoặc đặt CHROME=/path/to/chrome)
"""
import html, os, pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets'

P = {
    'dark': dict(name='lieu-dark', bg='#141c1f', dim='#11181a', deep='#0b1012', panel='#1a2427', sel='#2c3d46', line='#1a2427',
                 border='#26343a', lnr='#606c6a', fg='#d2dcd6', hi='#e4ebe7', fg2='#c2ccc7', muted='#9fb0aa', cmt='#7e908b',
                 kw='#7ab2dc', fn='#81cdac', str='#d2d88a', type='#dfb490', num='#c5a9e6', esc='#79c2c0',
                 warn='#e9c260', err='#e18885', sig='#7ae4aa', add='#81cdac', mod='#7ab2dc'),
    'light': dict(name='lieu-light', bg='#edf2ef', dim='#e4ebe7', deep='#d7e1dc', panel='#e1e9e5', sel='#c3d9d1', line='#e4ebe7',
                  border='#c8d4cf', lnr='#7e8985', fg='#1f2e2c', hi='#132020', fg2='#2f403c', muted='#4d605b', cmt='#5c6d66',
                  kw='#1c699a', fn='#007a56', str='#6b6f00', type='#8d5d30', num='#725196', esc='#1f7471',
                  warn='#8e6000', err='#aa4144', sig='#007d3c', add='#007a56', mod='#1c699a'),
}

# (role, text) — role là khoá trong P
CODE = [
    [('kw', 'import'), ('p', ' { '), ('fg', 'readFile'), ('p', ' } '), ('kw', 'from'), ('p', ' '), ('str', '"node:fs/promises"')],
    [('kw', 'import type'), ('p', ' { '), ('type', 'Session'), ('p', ' } '), ('kw', 'from'), ('p', ' '), ('str', '"./types"')],
    [],
    [('cmt', '// Đếm chuỗi ngày làm việc liên tục')],
    [('kw', 'export async function'), ('p', ' '), ('fn', 'streak'), ('p', '('), ('fg2', 'path'), ('p', ': '), ('type', 'string'), ('p', '): '), ('type', 'Promise'), ('p', '<'), ('type', 'number'), ('p', '> {')],
    [('p', '  '), ('kw', 'const'), ('fg', ' days'), ('p', ': '), ('type', 'Session'), ('p', '[] = '), ('type', 'JSON'), ('p', '.'), ('fn', 'parse'), ('p', '('), ('kw', 'await'), ('p', ' '), ('fn', 'readFile'), ('p', '('), ('fg2', 'path'), ('p', ', '), ('str', '"utf8"'), ('p', '))')],
    [('p', '  '), ('kw', 'const'), ('fg', ' GOAL'), ('p', ' = '), ('num', '240'), ('p', ' '), ('cmt', '// phút')],
    [('p', '  '), ('kw', 'let'), ('fg', ' count'), ('p', ' = '), ('num', '0')],
    [],
    [('p', '  '), ('kw', 'for'), ('p', ' ('), ('kw', 'const'), ('fg', ' day'), ('p', ' '), ('kw', 'of'), ('fg', ' days'), ('p', '.'), ('fn', 'reverse'), ('p', '()) {')],
    [('p', '    '), ('kw', 'if'), ('p', ' ('), ('fg', 'day'), ('p', '.'), ('fg2', 'minutes'), ('p', ' < '), ('fg', 'GOAL'), ('p', ') '), ('kw', 'break')],
    [('p', '    '), ('fg', 'count'), ('p', ' += '), ('num', '1')],
    [('p', '  }')],
    [('p', '  '), ('kw', 'return'), ('fg', ' count')],
    [('p', '}')],
    [],
    [('kw', 'const'), ('fg', ' total'), ('p', ' = '), ('kw', 'await'), ('p', ' '), ('fn', 'streak'), ('p', '('), ('str', '"./sessions.json"'), ('p', ')')],
    [('kw', 'const'), ('fg', ' unused'), ('p', ' = '), ('num', 'true')],
    [('type', 'console'), ('p', '.'), ('fn', 'log'), ('p', '('), ('str', '`'), ('esc', '${'), ('fg', 'total'), ('esc', '}'), ('str', ' ngày liên tiếp\\n`'), ('p', ')')],
]
GUTTER = {5: 'mod', 6: 'mod', 17: 'add', 18: 'add'}   # dòng (1-based) → màu git gutter
CURSOR_LINE = 11
WARN_LINE = 18

TERM = [
    [('fn', '~/lieu'), ('p', ' '), ('kw', 'main'), ('p', ' '), ('sig', '❯'), ('fg', ' git log --oneline -3')],
    [('warn', 'a1c9e02'), ('fg', ' Spread syntax colors'), ('cmt', ' (HEAD → main)')],
    [('warn', '7f30b4d'), ('fg', ' Add lieu-light')],
    [('fn', '~/lieu'), ('p', ' '), ('kw', 'main'), ('p', ' '), ('err', '[!]'), ('p', ' '), ('sig', '❯'), ('fg', ' ')],
]

FILES = [('d', 'colors'), ('f', 'lieu.lua'), ('f', 'lieu.vim'), ('d', 'src'), ('a', 'streak.ts'), ('f', 'types.ts'), ('f', 'README.md')]

FONT = "'Paper Mono', 'JetBrains Mono', 'SF Mono', Menlo, monospace"
UI = "-apple-system, 'SF Pro Text', 'Segoe UI', Inter, sans-serif"


def spans(tokens, c):
    out = []
    for role, text in tokens:
        col = c['muted'] if role == 'p' else c[role]
        out.append(f'<span style="color:{col}">{html.escape(text)}</span>')
    return ''.join(out) or '&nbsp;'


def editor(mode, width=1120, code_rows=None):
    c = P[mode]
    rows = []
    for i, toks in enumerate(CODE[:code_rows] if code_rows else CODE, 1):
        g = GUTTER.get(i)
        gut = f'<span style="display:inline-block;width:3px;height:100%;background:{c[g]};border-radius:2px"></span>' if g else ''
        bg = c['line'] if i == CURSOR_LINE else 'transparent'
        lcol = c['muted'] if i == CURSOR_LINE else c['lnr']
        body = spans(toks, c)
        if i == CURSOR_LINE:
            body += f'<span style="display:inline-block;width:2px;height:17px;background:{c["sig"]};vertical-align:-3px;margin-left:1px"></span>'
        if i == WARN_LINE:
            body = body.replace('> unused</span>', f'> <span style="text-decoration:underline wavy {c["warn"]};text-underline-offset:5px">unused</span></span>', 1)
            body += f'<span style="color:{c["warn"]};opacity:.85;margin-left:28px">● \'unused\' is declared but never read</span>'
        rows.append(f'<div style="display:flex;height:24px;align-items:center;background:{bg}">'
                    f'<span style="width:6px;height:24px;display:flex;justify-content:center">{gut}</span>'
                    f'<span style="width:40px;text-align:right;color:{lcol};padding-right:18px">{i}</span>'
                    f'<span style="white-space:pre">{body}</span></div>')
    tree = []
    for kind, name in FILES:
        if kind == 'd':
            tree.append(f'<div style="color:{c["muted"]};padding:4px 16px">▾ {name}</div>')
        else:
            active = kind == 'a'
            tree.append(f'<div style="padding:4px 16px 4px 32px;color:{c["hi"] if active else c["fg2"]};'
                        f'background:{c["sel"] if active else "transparent"}">{name}</div>')
    term = ''.join(f'<div style="white-space:pre;height:22px">{spans(t, c)}</div>' for t in TERM)
    dot = lambda col: f'<span style="width:12px;height:12px;border-radius:6px;background:{col};display:inline-block"></span>'
    return f'''
<div style="width:{width}px;background:{c['bg']};border-radius:14px;overflow:hidden;
  box-shadow:0 30px 80px rgba(0,0,0,.35),0 0 0 1px {c['border']};font-family:{UI};font-size:13px;color:{c['fg']}">
  <div style="height:40px;background:{c['dim']};display:flex;align-items:center;gap:8px;padding:0 16px;border-bottom:1px solid {c['border']}">
    {dot('#e18885')}{dot('#e9c260')}{dot('#81cdac')}
    <span style="flex:1;text-align:center;color:{c['cmt']};font-size:12px">streak.ts — lieu</span>
  </div>
  <div style="display:flex">
    <div style="width:210px;background:{c['dim']};border-right:1px solid {c['border']};padding:12px 0;font-size:13px">
      <div style="color:{c['cmt']};font-size:11px;letter-spacing:.08em;padding:0 16px 8px">EXPLORER</div>
      {''.join(tree)}
    </div>
    <div style="flex:1;min-width:0">
      <div style="display:flex;height:36px;background:{c['dim']};border-bottom:1px solid {c['border']}">
        <div style="padding:0 18px;display:flex;align-items:center;background:{c['bg']};color:{c['hi']};border-top:2px solid {c['sig']}">streak.ts</div>
        <div style="padding:0 18px;display:flex;align-items:center;color:{c['cmt']}">types.ts</div>
      </div>
      <div style="font-family:{FONT};font-size:14px;padding:12px 0 14px">{''.join(rows)}</div>
      <div style="border-top:1px solid {c['border']};background:{c['dim']};padding:10px 22px 14px;font-family:{FONT};font-size:13px">
        <div style="color:{c['cmt']};font-family:{UI};font-size:11px;letter-spacing:.08em;margin-bottom:6px">TERMINAL</div>{term}
      </div>
    </div>
  </div>
  <div style="height:26px;background:{c['dim']};border-top:1px solid {c['border']};display:flex;align-items:center;gap:18px;padding:0 14px;font-size:12px;color:{c['muted']}">
    <span style="color:{c['sig']}">● main</span><span style="color:{c['err']}">✕ 0</span><span style="color:{c['warn']}">▲ 1</span>
    <span style="flex:1"></span><span>TypeScript</span><span>UTF-8</span><span>{c['name']}</span>
  </div>
</div>'''


def page(body, w, h, bg):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{w}px;height:{h}px;background:{bg};overflow:hidden;-webkit-font-smoothing:antialiased}}
</style></head><body>{body}</body></html>'''


def hero():
    d, l = P['dark'], P['light']
    sw = ''.join(f'<span style="width:44px;height:44px;border-radius:12px;background:{d[k]};display:inline-block"></span>'
                 for k in ('kw', 'fn', 'str', 'type', 'num', 'esc', 'warn', 'err'))
    body = f'''
<div style="position:relative;width:1600px;height:900px;background:{d['deep']};overflow:hidden;font-family:{UI}">
  <div style="position:absolute;left:96px;top:96px;width:520px">
    <div style="font-size:15px;letter-spacing:.2em;color:{d['sig']};font-weight:600">COLORSCHEME</div>
    <div style="font-size:128px;line-height:1;font-weight:700;color:{d['hi']};letter-spacing:-.03em;margin-top:18px">Liễu</div>
    <div style="font-size:26px;line-height:1.45;color:{d['muted']};margin-top:28px">Nền mực xanh nước, chữ màu lá.<br>Dịu mắt cho cả ngày làm việc.</div>
    <div style="display:flex;gap:12px;margin-top:44px">{sw}</div>
    <div style="font-size:16px;color:{d['cmt']};margin-top:44px;line-height:1.7">Neovim · Vim · VS Code · Chrome<br>WezTerm · Ghostty · Rex · Starship</div>
  </div>
  <div style="position:absolute;left:760px;top:92px;transform:scale(.78);transform-origin:top left;opacity:.97">{editor('light', 1060, 16)}</div>
  <div style="position:absolute;left:640px;top:300px;transform:scale(.78);transform-origin:top left">{editor('dark', 1060, 16)}</div>
</div>'''
    return page(body, 1600, 900, d['deep'])


def preview(mode):
    c = P[mode]
    return page(f'<div style="padding:56px;background:{c["deep"]}">{editor(mode)}</div>', 1232, 790, c['deep'])


def palette():
    roles = [('kw', 'keyword'), ('fn', 'function'), ('str', 'string'), ('type', 'type'), ('num', 'number'),
             ('esc', 'special'), ('warn', 'warning'), ('err', 'error'), ('sig', 'accent')]
    blocks = []
    for mode in ('dark', 'light'):
        c = P[mode]
        base = [('bg', 'background'), ('fg', 'text'), ('cmt', 'comment')]
        cells = ''.join(
            f'<div style="display:flex;flex-direction:column;gap:8px">'
            f'<div style="height:72px;border-radius:12px;background:{c[k]};box-shadow:inset 0 0 0 1px {c["border"]}"></div>'
            f'<div style="font-size:13px;color:{c["muted"]}">{label}</div>'
            f'<div style="font-family:{FONT};font-size:13px;color:{c["fg"]}">{c[k]}</div></div>'
            for k, label in base + roles)
        blocks.append(f'''<div style="background:{c['bg']};padding:36px 40px 40px;flex:1">
          <div style="font-size:22px;font-weight:600;color:{c['hi']};margin-bottom:24px">{c['name']}</div>
          <div style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:20px 18px">{cells}</div></div>''')
    body = f'<div style="display:flex;width:1600px;font-family:{UI}">{"".join(blocks)}</div>'
    return page(body, 1600, 384, P['dark']['bg'])


def social():
    d = P['dark']
    sw = ''.join(f'<span style="width:34px;height:34px;border-radius:9px;background:{d[k]};display:inline-block"></span>'
                 for k in ('kw', 'fn', 'str', 'type', 'num', 'esc', 'warn', 'err'))
    body = f'''
<div style="position:relative;width:1280px;height:640px;background:{d['deep']};overflow:hidden;font-family:{UI}">
  <div style="position:absolute;left:72px;top:92px;width:470px">
    <div style="font-size:14px;letter-spacing:.2em;color:{d['sig']};font-weight:600">COLORSCHEME</div>
    <div style="font-size:112px;line-height:1;font-weight:700;color:{d['hi']};letter-spacing:-.03em;margin-top:16px">Liễu</div>
    <div style="font-size:22px;line-height:1.5;color:{d['muted']};margin-top:24px">Calm dark &amp; light theme<br>for long working days.</div>
    <div style="display:flex;gap:10px;margin-top:36px">{sw}</div>
    <div style="font-size:15px;color:{d['cmt']};margin-top:36px;line-height:1.7">Neovim · Vim · VS Code · Chrome<br>WezTerm · Ghostty · iTerm2 · Starship</div>
  </div>
  <div style="position:absolute;left:600px;top:56px;transform:scale(.62);transform-origin:top left">{editor('light', 1060, 16)}</div>
  <div style="position:absolute;left:540px;top:180px;transform:scale(.62);transform-origin:top left">{editor('dark', 1060, 16)}</div>
</div>'''
    return page(body, 1280, 640, d['deep'])


def chrome_bin():
    cands = [os.environ.get('CHROME'), '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
             shutil.which('google-chrome'), shutil.which('chromium'), shutil.which('chromium-browser')]
    for c in cands:
        if c and os.path.exists(c):
            return c
    sys.exit('Không tìm thấy Chrome. Đặt biến CHROME=/đường/dẫn/chrome')


def shoot(name, doc, w, h):
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp) / f'{name}.html'
        f.write_text(doc, encoding='utf-8')
        out = OUT / f'{name}.png'
        subprocess.run([chrome_bin(), '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={tmp}/profile',
                        '--force-device-scale-factor=' + ('1' if name == 'social' else '2'), f'--window-size={w},{h}', f'--screenshot={out}', f.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(out.relative_to(ROOT))


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    shoot('hero', hero(), 1600, 900)
    shoot('preview-dark', preview('dark'), 1232, 790)
    shoot('preview-light', preview('light'), 1232, 790)
    shoot('palette', palette(), 1600, 384)
    shoot('social', social(), 1280, 640)
