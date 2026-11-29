# Apps in the suite and their accent colours

Each app has its own accent, so the user sees at once which app is open. Everything else is shared
(`house-style.css`). Add a new app here before you build it; `scripts/check_house_style.py` checks the contrast.

| App | Folder | GitHub repo | Theme key | Accent | Logo icon |
|---|---|---|---|---|---|
| TensorTailor | `D:\AI\tools\llmfit-studio` | jan-stegeman/tensortailor | `tt-theme` | indigo | "T" line icon |
| GlyphGarage | `D:\AI\tools\glyph-garage` | jan-stegeman/glyphgarage (private) | `gg-theme` | teal | "G" with a spark |
| PromptPrism | `D:\AI\tools\prompt-prism` | jan-stegeman/promptprism (planned, private) | `pp-theme` | fuchsia | prism: triangle, one ray in, two out |
| LensLoom | `D:\AI\tools\lens-loom` | jan-stegeman/lensloom (private) | `ll-theme` | violet | lens aperture (Lucide "aperture", ISC) |

## Accent tokens

Put them in the same three blocks as the shared tokens: `:root`, the dark `@media` block and
`:root[data-theme="dark"]`. The `--logo-*` tokens can stay in `:root` only (the logo looks the same in both themes).

### TensorTailor: indigo (the reference; its .logo has the gradient written in)

| Token | Light | Dark |
|---|---|---|
| `--accent` | `#4f46e5` | `#8a8cff` |
| `--accent-2` | `#4338ca` | `#6d6ff5` |
| `--accent-soft` | `rgba(79, 70, 229, .09)` | `rgba(138, 140, 255, .13)` |
| `--accent-text` | `#ffffff` | `#0b0d14` |
| `--accent-ring` | `rgba(79, 70, 229, .3)` | `rgba(138, 140, 255, .35)` |
| logo 1 / 2 / 3 / glow | `#a8aaff` / `#6d6ff5` / `#3b2fc9` / `rgba(109, 111, 245, .42)` | same |

### GlyphGarage: teal

| Token | Light | Dark |
|---|---|---|
| `--accent` | `#0f766e` | `#2dd4bf` |
| `--accent-2` | `#115e59` | `#14b8a6` |
| `--accent-soft` | `rgba(15, 118, 110, .09)` | `rgba(45, 212, 191, .12)` |
| `--accent-text` | `#ffffff` | `#04201d` |
| `--accent-ring` | `rgba(15, 118, 110, .3)` | `rgba(45, 212, 191, .35)` |
| logo 1 / 2 / 3 / glow | `#8af0e2` / `#14b8a6` / `#0f5f58` / `rgba(20, 184, 166, .42)` | same |

Note: teal is close to the green status colour (`--perfect`), so GlyphGarage's "Offline" badge is neutral grey.

### PromptPrism: fuchsia (chosen by the user 2026-11-18 from fuchsia, pink and purple)

| Token | Light | Dark |
|---|---|---|
| `--accent` | `#a21caf` | `#e879f9` |
| `--accent-2` | `#86198f` | `#d946ef` |
| `--accent-soft` | `rgba(162, 28, 175, .09)` | `rgba(232, 121, 249, .13)` |
| `--accent-text` | `#ffffff` | `#1a0520` |
| `--accent-ring` | `rgba(162, 28, 175, .3)` | `rgba(232, 121, 249, .35)` |
| logo 1 / 2 / 3 / glow | `#f5b4ff` / `#d946ef` / `#86198f` / `rgba(217, 70, 239, .42)` | same |

Contrast measured in headless Chrome: accent on panel 6.3:1 light / 7.4:1 dark, on bg 5.8:1 / 8.0:1, button text
6.3:1 / 7.9:1.

### LensLoom: violet (chosen by the user 2026-11-28 from violet, lime/olive and graphite)

LensLoom is the first app with a local server (Python on 127.0.0.1, keeps the Flux model loaded); its page talks only
to that server. Preview: `D:\AI\tools\lens-loom\design\accent-preview.html`.

| Token | Light | Dark |
|---|---|---|
| `--accent` | `#6d28d9` | `#a78bfa` |
| `--accent-2` | `#5b21b6` | `#8b5cf6` |
| `--accent-soft` | `rgba(109, 40, 217, .09)` | `rgba(167, 139, 250, .13)` |
| `--accent-text` | `#ffffff` | `#120a24` |
| `--accent-ring` | `rgba(109, 40, 217, .3)` | `rgba(167, 139, 250, .35)` |
| logo 1 / 2 / 3 / glow | `#c4b5fd` / `#8b5cf6` / `#4c1d95` / `rgba(139, 92, 246, .42)` | same |

Contrast measured in headless Chrome: accent on panel 7.1:1 light / 6.7:1 dark, on bg 6.6:1 / 7.2:1, button text
7.1:1 / 7.0:1.

## Picking a colour for a new app

- Not used by another app above, and clearly different from the status colours: green `--perfect` (good),
  blue `--good` (info), amber `--marginal` (warning), red `--tight` (fault). Those keep their meaning in every app.
- Free examples: rose (light `#be123c`, dark `#fb7185`), pink (light `#be185d`, dark `#f472b6`). Rose and pink are
  near red: only for an app without fault messages. Purple (`#7e22ce` / `#c084fc`) is close to TensorTailor's indigo.
- Contrast (WCAG AA, 4.5:1 or more), checked by the script: `--accent` on `--panel` and on `--bg`, and
  `--accent-text` on `--accent`, in light and in dark.
- Show the user 2-3 accent choices as pictures (light and dark) and let them choose.
