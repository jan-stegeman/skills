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
