# Trader Expert — Daily Dashboard

Paper/research only. **Not financial advice.** No brokerage access; nothing here places or recommends a trade.

A Clean Fintech HTML dashboard that reads all market and book figures from `data.json` in the same folder. The HTML and CSS are static. On load the page runs `fetch('data.json', { cache: 'no-store' })` and renders the score, regime, flags, scanner, opportunities, portfolio health, data date, holdings freshness and the paper-only label.

Intended private repo: `ysalem2404/trading-dashboard`.

## Open it locally

Opening `dashboard.html` or `index.html` as a `file://` URL will fail in Chrome — `fetch()` of a local JSON file is blocked. Serve the folder instead:

```bash
cd /path/to/trading-dashboard
python3 -m http.server 8080
```

Then open [http://127.0.0.1:8080/](http://127.0.0.1:8080/). `index.html` is a copy of `dashboard.html` so GitHub Pages works at the repo root.

## Theme toggle

The header switch flips Dark and Light via CSS variables and `html[data-theme]`.

- An inline script in `<head>`, before the stylesheet, sets the theme so the first paint is already correct.
- Dark is the default on first load. The page does not follow `prefers-color-scheme`.
- Choice order: `?theme=light` or `?theme=dark` (not written to storage) → a theme the user saved in `localStorage.te-dashboard-theme-v2` → Dark.
- Click or Enter/Space persists the choice under that new key (earlier `te-dashboard-theme` values are ignored). The control is at least 44×44px, with `aria-label` and `aria-pressed` (pressed = Light).
- Dark mode is a navy page (`#0B1C33`) with slate cards (`#13203A` / `#18284A`) and light text. Light mode is a light-grey page with white cards and dark text. Status colours (`#2E9E5B`, `#D64541`, `#F2A541`, `#1A9E9E`, `#8A8F98`) stay the same on dots, bars and gauges. Badge text uses ink-on-tint chips that are AA in both themes.

## What’s in `data.json` (and what isn’t)

The sample file is generated from the Friday 28 Nov 2026 master report (scores, regime, flags, PM ideas, scanner, roadmap actions, list averages, coverage, holdings as-of dates).

**Included:** scores, modes, priced-in labels, weights as *shares of the gap* and coverage percentages, list averages, tickers, rationales, freshness dates.

**Not included:** account dollar balances (UTMA / SEP-IRA market values and cash). The repo is private, but those figures are still omitted. Coverage is shown as a percentage of account value scored, not as a dollar amount.

## Regenerating `data.json`

From the trading-journal workspace (the exporter reads Thalassa’s holdings file as read-only and never copies it):

```bash
python3 /workspace/trading-journal/tools/dashboard/export_data.py --date 2026-11-28 --data-out data.json
# or rebuild the whole repo folder (HTML shell, schema, README, data):
python3 /workspace/trading-journal/tools/dashboard/export_data.py --date 2026-11-28 --repo-out /workspace/trading-journal/dashboard-repo
```

`build_dashboard.py` accepts the same `--data-out` and `--repo-out` flags.

## Schema

`schema_version` must be `1`. Required fields: `schema_version`, `meta.date`, `score.value` or `score.display`, `regime.state` or `regime.label`, `flags.red`, `flags.amber`. Optional sections (`scanner`, `ideas`, `accounts`, `gap_contributors`, `actions`, `list_averages`, `black_horse`, `discovery`, `holdings_as_of`, `coverage`) may be omitted; the page shows **n/a** and does not break. See `data.schema.json`.

If the fetch or parse fails, or a required field is missing, the page shows an error card that says what failed and how to fix it (including the `file://` gotcha).

## Layout

- Desktop: three KPI cards, then Scanner / Top Opportunities / Portfolio Health, then Black Horse and Discovery.
- Tablet (≤1024px): two-column main grid; Portfolio Health spans both columns. Tables stack at ≤800px.
- Phone (≤640px): a single column; Score is full width, Regime and Flags sit side by side. No page-level horizontal scroll.

## Publish (do this yourself; this folder is only prepared)

```bash
cd /workspace/trading-journal/dashboard-repo
python3 -m http.server 8080   # sanity-check at http://127.0.0.1:8080/
git init
git add .
git commit -m "Initial trading dashboard (paper/research only)"
gh repo create ysalem2404/trading-dashboard --private --source . --push
```

Then enable GitHub Pages on the `main` branch if you want the hosted URL.
