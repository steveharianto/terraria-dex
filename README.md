# TerrariaDex

A fast, static reference wiki for Terraria covering **6,138 items**, **34 bosses**, **3,961 recipes**, and **69 armor sets** with instant search, interactive crafting graphs, and a stage-by-class progression grid.

**Live site:** [steveharianto.github.io/terraria-dex](https://steveharianto.github.io/terraria-dex/)

## Features

- **Wiki Explorer** — Clean item and boss pages focused strictly on actionable information: Overview, Effects & Boosts, Armor Set Bonuses, How to Get (crafting benches, Shimmer, NPC vendors, enemy/boss drops, chests/crates), Used to Craft, Crafted at This Bench, and boss spawn guides.
- **Spotlight Search (`Ctrl+K` or `/`)** — Keyboard-first instant lookup with in-row answers, ingredient chips, split preview (`→`), recent queries, and query operators:
  - `@anvil`, `@bench` — filter by crafting station
  - `#melee`, `#ranged`, `#magic`, `#summon` — filter by damage class
  - `!plantera` or `!` — search bosses directly
- **Interactive Crafting Graph** — 3-column SVG cubic-bezier crafting tree (both embedded in item pages and fullscreen) with expandable nested sub-ingredients (`+`/`−`), Shimmer edges, `Used in` outputs, click-to-recenter navigation, and breadcrumbs.
- **Progression Grid** — 11 boss-gate stage rows × 6 columns (`Melee`, `Ranged`, `Magic`, `Summon`, `Armor Sets`, `Accessories`) with stage highlighting, in-game Terraria hover tooltips, clickable boss gate chips, and a quick-detail slide-over drawer.
- **Pure Static, Zero Build Step** — Vanilla HTML, CSS, and JavaScript. Works directly on GitHub Pages or by opening `index.html` locally.

## Keyboard Shortcuts

| Shortcut                     | Action                                     |
| ---------------------------- | ------------------------------------------ |
| `Ctrl+K` or `/`              | Open Spotlight Search                      |
| `↑` / `↓`                    | Navigate results (Spotlight or Wiki list)  |
| `→` (in Spotlight)           | Open split preview panel                   |
| `Tab` (in Spotlight preview) | Cycle clickable ingredient / output chips  |
| `Enter`                      | Open selected item or boss                 |
| `Alt+←`                      | Navigate back in Wiki history              |
| `Esc`                        | Clear query or close active modal / drawer |

## Project Structure

```text
terrariadex/
├── index.html              # Application shell
├── .nojekyll               # Disables Jekyll on GitHub Pages
├── css/
│   ├── base.css            # Theme tokens, Terraria bevel UI, topbar, modals, tooltips
│   ├── wiki.css            # Wiki explorer layout, item & boss detail sections
│   ├── spotlight.css       # Spotlight search modal & split preview
│   ├── graph.css           # Embedded & fullscreen SVG crafting graph
│   └── grid.css            # Progression grid matrix & slide-over drawer
├── js/
│   ├── store.js            # Constants, single-pass O(1) data indexes, search & recipe helpers
│   ├── ui.js               # Formatting, sprite retry loader, tooltips, watchlist & modals
│   ├── graph.js            # Reusable 3-column SVG crafting graph controller
│   ├── grid.js             # Lazy-built progression grid & quick-detail drawer
│   ├── spotlight.js        # Spotlight overlay search & keyboard drill-down
│   ├── wiki.js             # Wiki list, landing view, item & boss detail renderers
│   └── main.js             # View router, hash navigation & global shortcuts
├── data/
│   └── terraria-data.js    # Pre-built Terraria dataset loaded by the browser
└── scripts/
    ├── scrape_wiki.py      # Rebuilds dataset from terraria.wiki.gg
    └── enrich_data.py      # Applies source enrichment and sprite overrides
```

## Local Development

Open `index.html` directly in a browser, or run any static file server:

```bash
python -m http.server 8765
```

Then visit `http://localhost:8765/`.

### Rebuilding Data (Optional)

```bash
python scripts/scrape_wiki.py
python scripts/enrich_data.py
```

## Deploying to GitHub Pages

1. Push this repository to `https://github.com/steveharianto/terraria-dex`.
2. Open **Settings → Pages** in GitHub.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**, select `main` and `/ (root)`, and save.
4. Your site will be live at `https://steveharianto.github.io/terraria-dex/`.

## Data Attribution

Game data and sprites are sourced from the [Official Terraria Wiki (terraria.wiki.gg)](https://terraria.wiki.gg/). Terraria is a registered trademark of Re-Logic.
