# Review checklist: what the house-style script cannot see

`scripts/check_house_style.py` checks the colours, the version rules and the top-bar items it can find in the page
text. Give this list to every reviewer of an app's look (Antigravity, a second model, or yourself), together with
screenshots in light and dark at 1600 px and 1100 px wide. Each point gets "OK" or a fault with its screenshot.

1. Top bar (SKILL.md section 4): logo square, name, and under it the version line, small and faint; search with the
   `/` key hint in the middle; Help (`?`) and the Tools menu (three lines) on the right.
2. Version (section 6): the line under the name shows `vYYYY.MM.DD` or `dev build <commit>`, never `dev build local`
   on a build from git; About and licences shows the version, the build date and the commit.
3. The Tools menu has "Light or dark" (key `T`), "Single-key shortcuts" (On/Off) and "About and licences".
4. Each screen uses the components of `components.md` (sizes, fonts, spacing); compare with the same screen in the
   sister apps. A pattern that is not in components.md is a fault, not a new style.
5. Nothing is cut off or runs out of its box at 1100 px: long names, paths, buttons, table cells, dialogs.
6. Light and dark both readable; status colours (green, blue, amber, red) only with their meaning.
7. Keyboard: `/` focuses search, `Esc` clears or closes, `?` opens Help, `T` changes the theme, and the focus ring
   is visible on every control.
8. Every icon and label on screen has its own Help row that shows it.
9. Text is natural British English (colour, licence), no clipped word lists, and no old name of the app is left
   (page title, menus, Help, About, window titles, stored keys such as `<prefix>-theme`).
10. Calm and focus (added 2026-12-04, BootBay GUI review): a long list does not show a wall of filled buttons (one
    filled main button per view; rows follow components.md "Long lists"); a state that holds for the whole page is
    said once, not in every row; after a click that changes the view, the focus lands on the new view's heading; a
    search does not leave the old view marked in the side bar.
11. One voice for screen readers (added 2026-12-04, PromptPrism release review): a line that changes by itself (a
    waiting line with seconds, a count line, an error line under a box) is not a live region when the page's
    announcer already says the same; nothing is read every second; a redraw or an Undo never drops the focus to the
    top of the page. The script warns only for an `.ai-busy` tag that is live by its own attributes or is an
    `<output>`; a live element around it is checked here, by hand.
12. Labels on a tinted item (added 2026-12-05, TensorTailor review): select a row (or open the current item) that
    holds status labels or chips, in light and dark. Each label there keeps a solid `--panel` under its `-soft` fill
    (components.md "Status labels") and reaches 4.5:1; on the bare accent tint it falls to about 3.9-4.3:1. The script
    cannot see this: it does not know which labels sit inside a selected item.
13. Zoom and single pointer (added 2026-12-05, PromptPrism full check): at 150% zoom (or an 800 × 600 window) the page
    scrolls sideways and Help and the ☰ Tools menu can be reached; everything you can drag on a picture (a corner, a
    box, a grip) can also be placed with two clicks (components.md "Picture editor", Click to place); in a question bar
    the safe choice is the filled button.
