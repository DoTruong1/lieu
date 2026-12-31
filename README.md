<p align="center">
  <img src="assets/hero.png" alt="Liễu colorscheme — dark and light editor windows" width="100%">
</p>

<h1 align="center">Liễu</h1>

<p align="center">
  <em>A calm colorscheme for long working days — deep ink-water background, leaf-green text.</em><br>
  <sub>Nền mực xanh nước, chữ màu lá. Dịu mắt cho cả ngày làm việc.</sub>
</p>

<p align="center">
  Neovim · Vim · VS Code · T3 Code · Chrome · WezTerm · Ghostty · iTerm2 · Rex · Starship
</p>

---

**Liễu** (*Lieu*) is a dark and light colorscheme for **Neovim**, **Vim**, **VS Code**, **WezTerm**, **Ghostty**, **iTerm2** and **Chrome** — a low-contrast, easy-on-the-eyes theme with Treesitter and LSP support that switches between dark and light with your system.

Two variants, named the same everywhere so they're easy to type in any config: **`lieu-dark`** and **`lieu-light`**.

## Inspiration

**Liễu** (“willow”) started from a simple wish: a palette you can look at for eight hours and still like the next morning.

The image behind it is a willow leaning over still water. In the Vietnamese tradition of *ngũ hành* (the five elements), the willow belongs to **Mộc** (Wood), and Wood is nourished by **Thủy** (Water). The palette is built the same way:

| Element | Role in Liễu | Colors |
|---|---|---|
| **Thủy** · Water — nourishes | The ground: background, keywords, numbers | deep ink-moss, river blue, jade water |
| **Mộc** · Wood — grows | What lives on it: text, functions, strings, the accent | willow leaf, young rice, fresh shoot |
| **Thổ** · Earth — sparingly | Warmth for contrast: types, warnings | willow bark, ochre |
| **Hỏa** · Fire — rarely | Only what must interrupt you: errors. No purple in the syntax | soft coral |
| **Kim** · Metal — avoided | No pure white, no neutral grey; every grey leans green | — |

The symbolism gives the palette its meaning. The colors still had to pass the practical tests below.

## Design principles

- **Not too dark, not too bright.** The background is never `#000`, text is never `#fff`. Body text sits at ~12:1 contrast — crisp without glare.
- **Every syntax color is readable.** All of them, comments included, meet WCAG AA (≥ 4.5:1) in both variants.
- **Colors you can tell apart at a glance.** Syntax hues are spaced ≥ 9 ΔE apart in OKLab *and* vary in lightness, so keyword, function, string, type and number never blur together.
- **Quiet, with one spark.** Accents share a low chroma; a single brighter green marks only where your attention should be — cursor, active tab, prompt.
- **No italics.** Many monospace fonts (e.g. Paper Mono) ship no true italic, and faux-slanted text looks worse than none.
- **Follows your system.** Light and dark switch automatically wherever the tool allows.

## Preview

<p align="center">
  <img src="assets/preview-dark.png" alt="lieu-dark — editor preview" width="49%">
  <img src="assets/preview-light.png" alt="lieu-light — editor preview" width="49%">
</p>

## Palette

<p align="center">
  <img src="assets/palette.png" alt="lieu-dark and lieu-light color palette" width="100%">
</p>

| Role | `lieu-dark` | `lieu-light` |
|---|---|---|
| Background | `#141c1a` | `#eff2ec` |
| Text — willow leaf | `#c5dbc8` | `#213324` |
| Comment | `#7a8b81` | `#5d6e64` |
| Keyword — river | `#73adcc` | `#195579` |
| Function — leaf | `#85cf95` | `#0f6a31` |
| String — young rice | `#cce298` | `#6b6f0e` |
| Type — willow bark | `#d3ac8a` | `#80562f` |
| Number — jade water | `#8bd7d7` | `#007772` |
| Warning | `#e9c260` | `#8e6000` |
| Error | `#e18885` | `#aa4144` |
| Accent — fresh shoot | `#85eba3` | `#007c2c` |

## Install

### Quick install

```sh
git clone https://github.com/DoTruong1/lieu.git ~/.local/share/lieu
cd ~/.local/share/lieu
./install.sh            # installs for every supported tool it finds
```

```sh
./install.sh nvim vscode    # only the tools you name
./install.sh --dry-run      # show what would happen, change nothing
./install.sh --uninstall    # remove what the installer added
```

The installer symlinks files from the repo, so `git pull` updates the theme everywhere. Existing files are backed up as `*.bak.<timestamp>`, never overwritten.

### Neovim

With [lazy.nvim](https://github.com/folke/lazy.nvim):

```lua
{
  'DoTruong1/lieu',
  lazy = false,
  priority = 1000,
  config = function() vim.cmd.colorscheme('lieu') end,
}
```

`lieu` follows `vim.o.background`; use `lieu-dark` or `lieu-light` to pin one variant.

Covers Treesitter, LSP semantic tokens, diagnostics, diff, terminal colors and common plugins (gitsigns, telescope, nvim-cmp / blink.cmp, which-key, indent-blankline, nvim-tree, neo-tree, mini).

### Vim

```vim
colorscheme lieu        " follows 'background'
colorscheme lieu-dark   " or pin a variant: lieu-dark / lieu-light
```

### VS Code

```sh
tools/build-vsix.sh
code --install-extension vscode/build/lieu-theme.vsix
```

Switch automatically with the OS:

```jsonc
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "lieu-dark",
"workbench.preferredLightColorTheme": "lieu-light"
```

### Chrome

Open `chrome://extensions` → enable **Developer mode** → **Load unpacked** → choose `chrome/` (dark) or `chrome-light/` (light). Chrome themes can't switch with the system, so pick one.

### WezTerm

Link `wezterm/colors/*.toml` into `~/.config/wezterm/colors/` (the installer does this), then:

```lua
config.color_scheme_dirs = { wezterm.home_dir .. '/.config/wezterm/colors' }
config.color_scheme = 'lieu-dark'   -- or 'lieu-light'
```

`wezterm/wezterm.lua` shows how to follow the system appearance live.

### Ghostty

```ini
theme = light:lieu-light,dark:lieu-dark
```

The theme files live in `ghostty/`; the installer links them into `~/.config/ghostty/themes/`.

### iTerm2

Double-click `iterm2/lieu-dark.itermcolors` and `iterm2/lieu-light.itermcolors`, then pick them in **Settings › Profiles › Colors** (enable *Use different colors for light mode and dark mode* to follow the system).

### Rex

**Settings › Themes › Import Theme** → `ghostty/lieu-dark` and `ghostty/lieu-light`, then set them as the dark and light themes. With the `rex` CLI and Remote Control enabled, `./install.sh rex` does this for you.

### T3 Code

```sh
t3 theme set t3/lieu.json
```

One theme that follows your light/dark setting. Or import `t3/lieu.json` in **Settings › Appearance**. T3 copies the file, so after `git pull` run `./install.sh t3` again.

### Starship

No palette needed. Use ANSI names (`green`, `blue`, `cyan`, `purple`, `yellow`, `red`, `bright-black`, `bright-green`) and the prompt follows the terminal theme. See [`starship/README.md`](starship/README.md).

## Repository layout

```
colors/lieu.lua          Neovim
colors/lieu.vim          Vim (defers to lieu.lua inside Neovim)
colors/lieu-{dark,light}.{lua,vim}  Pinned variants
vscode/                  VS Code extension (both variants)
chrome/  chrome-light/   Chrome themes (Manifest V3)
wezterm/                 WezTerm color schemes + example config
ghostty/                 Ghostty-format palettes (Ghostty, Rex)
t3/                      T3 Code theme (light + dark in one file)
iterm2/                  iTerm2 color presets
starship/                Prompt style suggestions
assets/                  README images
install.sh               Installer
palette.json             The palette — single source of truth
tools/build.py           Regenerate every theme from palette.json
tools/gen-light.py       Derive the light VS Code theme from the dark one
tools/build-vsix.sh      Package the VS Code extension (no vsce needed)
tools/gen-iterm.py       Generate iTerm2 presets from ghostty/
tools/screenshots.py     Re-render the README images (headless Chrome)
```

## Changing colors

1. Edit `palette.json`. Each variant lists the same roles (`bg`, `fg`, `keyword`, `function`, `string`, …) and the 16 ANSI colors.
2. Run `tools/build.py`. It regenerates `ghostty/`, `wezterm/colors/`, `iterm2/`, `t3/`, `chrome*/manifest.json`, the palette blocks in `colors/lieu.lua` and `colors/lieu.vim`, and the light VS Code theme.
3. The dark VS Code theme (`vscode/themes/lieu-dark-color-theme.json`) is edited by hand. If you add a VS Code-only color there, give it a light pair in `EXTRA` in `tools/gen-light.py`; the script warns about any color without one.
4. Bump `version` in `vscode/package.json` and `chrome*/manifest.json`, then run `tools/screenshots.py` to refresh the images.

## License

[Apache-2.0](LICENSE)
