#!/usr/bin/env python3
"""Sinh theme T3 Code (định dạng riêng của T3, version 1) từ palette.json.

Một file duy nhất t3/lieu.json chứa cả hai bản: sáng là gốc, tối nằm trong
variants.dark. Cài bằng: t3 theme set t3/lieu.json
"""
import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
pal = json.loads((root / 'palette.json').read_text())


def colors(c, dark):
    btn_fg = c['bg']
    return {
        'canvas': c['bg'], 'text': c['fg'], 'textMuted': c['muted'],
        'surface': c['panel'], 'surfaceRaised': c['panel'] if dark else '#f6f8f4', 'surfaceOverlay': c['panel'] if dark else '#f6f8f4',
        'border': c['border'], 'input': c['bg_dim'] if dark else '#f6f8f4', 'placeholder': c['comment'],
        'error': c['error'], 'warning': c['warning'],
        'accent': c['accent'], 'focus': c['accent'], 'accentForeground': btn_fg, 'accentSurface': c['sel'],
        'messageAction': c['accent'], 'messageActionForeground': btn_fg,
        'messageActionHover': c['function'],
        'codeBackground': c['bg_dim'],
        'searchMatchBackground': c['sel2'], 'searchMatchForeground': c['fg_hi'],
        'searchMatchActiveBackground': c['sel'], 'searchMatchActiveForeground': c['fg_hi'],
        'sidebar': c['bg_dim'], 'sidebarForeground': c['fg2'], 'sidebarBorder': c['border'],
        'sidebarRowHover': c['sel2'], 'sidebarRowActive': c['sel2'], 'sidebarRowSelected': c['sel'],
        'terminalBackground': c['bg'], 'terminalForeground': c['fg'], 'terminalCursor': c['accent'],
        'terminalSelection': c['sel'], 'terminalScrollbar': c['border'],
    }


def syntax(c):
    col = lambda k, bold=False: {'color': c[k], **({'font_weight': 700} if bold else {})}
    return {
        'foreground': col('fg'),
        'comment': col('comment'), 'string': col('string'), 'string.escape': col('number'), 'string.regex': col('number'),
        'number': col('number'), 'boolean': col('number'), 'constant': col('number'),
        'keyword': col('keyword'), 'keyword.declaration': col('keyword'), 'keyword.import': col('keyword'),
        'operator': col('muted'), 'punctuation': col('muted'),
        'function': col('function'), 'type': col('type'), 'namespace': col('type'),
        'variable': col('fg'), 'variable.parameter': col('fg2'), 'variable.special': col('keyword'), 'property': col('fg2'),
        'tag': col('keyword'), 'attribute': col('number'),
        'title': col('function', True), 'emphasis': {'font_style': 'italic'}, 'emphasis.strong': {'font_weight': 700},
        'link_uri': col('keyword'), 'text.literal': col('string'),
        'diff.plus': col('function'), 'diff.minus': col('error'),
    }


D, L = pal['dark'], pal['light']
theme = {
    'version': 1, 'id': 'lieu', 'name': 'Liễu', 'appearance': 'light',
    'colors': colors(L, False),
    'variants': {'dark': colors(D, True)},
    'syntax': {'light': syntax(L), 'dark': syntax(D)},
}
out = root / 't3/lieu.json'
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(theme, ensure_ascii=False, indent=2) + '\n')
print(out.relative_to(root))
