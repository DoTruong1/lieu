#!/usr/bin/env python3
"""Sinh iterm2/*.itermcolors từ palette Ghostty trong ghostty/."""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent

def parse(path):
    d, pal = {}, {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        k, v = [x.strip() for x in line.split('=', 1)]
        if k == 'palette':
            i, c = v.split('=')
            pal[int(i)] = c.lstrip('#')
        else:
            d[k] = v.lstrip('#')
    return d, pal

def entry(name, h):
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (f'\t<key>{name}</key>\n\t<dict>\n\t\t<key>Alpha Component</key><real>1</real>\n'
            f'\t\t<key>Blue Component</key><real>{b:.6f}</real>\n\t\t<key>Color Space</key><string>sRGB</string>\n'
            f'\t\t<key>Green Component</key><real>{g:.6f}</real>\n\t\t<key>Red Component</key><real>{r:.6f}</real>\n\t</dict>\n')

for src, out in (('ghostty/lieu-dark', 'iterm2/lieu-dark.itermcolors'), ('ghostty/lieu-light', 'iterm2/lieu-light.itermcolors')):
    d, pal = parse(root / src)
    body = ''.join(entry(f'Ansi {i} Color', pal[i]) for i in range(16))
    for key, val in (('Background Color', d['background']), ('Foreground Color', d['foreground']), ('Bold Color', d['foreground']),
                     ('Cursor Color', d['cursor-color']), ('Cursor Text Color', d['cursor-text']),
                     ('Selection Color', d['selection-background']), ('Selected Text Color', d['selection-foreground']),
                     ('Link Color', pal[4]), ('Cursor Guide Color', d['selection-background'])):
        body += entry(key, val)
    (root / out).write_text('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" '
                            '"http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n<plist version="1.0">\n<dict>\n' + body + '</dict>\n</plist>\n')
    print(out)
