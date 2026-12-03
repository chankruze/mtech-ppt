# M.Tech Pre-Dissertation: IPO Radar (report and presentation content)

Content for the pre-dissertation evaluation, prepared from the IPO Radar project (`~/personal/ipo-radar`) in the format of the samples in `samples/`.

- **Report**: assemble in Obsidian and export to PDF.
- **Presentation**: assemble in PowerPoint.

All numbers are real. They come from the production system on **3 December 2026** (backtest run 6, code `4f2dcfe58db1`, dataset hash `234e21d08e3f`).

## What's here

| Path | What it is |
|---|---|
| `Report.md` | **The full report as one note**: front matter, 6 chapters, references, appendix. Generated from `report/` |
| `report/00-…06-*.md` | The same report split by chapter, for editing. Run `scripts/build_report.sh` after editing to rebuild `Report.md` |
| `Slides.md` | **The presentation, slide by slide** (25 slides): title, on-slide text, which image to insert, speaker notes, plus likely viva questions |
| `assets/figures/` | All diagrams and charts as PNG (200–220 dpi): `fig3_*` diagrams, `fig4_*` data charts, `fig5_*` result charts |
| `assets/tables/` | Result tables as Markdown (already pasted into the report; handy for PowerPoint tables) |
| `assets/screenshots/` | Real system output: daily report pages and the monthly performance report (rendered from the PDFs) |
| `assets/samples/` | The original report PDFs those screenshots came from |
| `assets/dashboard_snapshots/` | The live dashboard pages saved as static HTML (see "Screenshots to take") |
| `assets/data/` | Data exported from production: dataset CSV (501 IPOs), backtest run JSON, every out-of-sample prediction, adopted models, Foodlink case data |
| `scripts/make_figures.py` | Regenerates every chart and table from `assets/data/` |
| `scripts/diagrams/*.dot` | Graphviz sources of the architecture, DFD, ER, deployment and methodology diagrams |
| `scripts/build_report.sh` | Joins `report/*.md` into `Report.md` |

## Fill in before submitting

Already filled: Chandan Kumar Mandal, Regd. No. 2507289004 (also used as the BPUT Roll No.), M.Tech in Computer Science and Engineering (Artificial Intelligence and Machine Learning).

Still to fill (search for `[` in `Report.md` and `Slides.md`):

- `[GUIDE NAME]` and `[Designation]`;
- `[COURSE COORDINATOR NAME]`, `[DEAN NAME]`. The sample uses Mr. Sibananda Behera and Prof. (Dr.) Abhaya Kumar Samal; confirm the current names.

Also:

- Page numbers in the Table of Contents (fill in after exporting).
- Attach the plagiarism report at the end.

## Report → PDF in Obsidian

1. Open the `mtech-dissertation` folder as a vault (or copy it into your vault).
2. Open `Report.md`. Images use Obsidian embeds (`![[fig3_1_architecture.png]]`), so they resolve wherever the files are in the vault.
3. Use the three-dot menu → **Export to PDF**. Choose A4 and the default margins, and turn "Include file name as title" off.
4. Page breaks are already placed (`<div style="page-break-after: always;"></div>`) after each front-matter page and chapter.
5. For a Times New Roman look like the sample, add a CSS snippet (Settings → Appearance → CSS snippets):

   ```css
   .markdown-preview-view, .markdown-rendered { font-family: "Times New Roman", serif; font-size: 12pt; line-height: 1.5; text-align: justify; }
   .markdown-rendered h2 { font-size: 14pt; text-transform: uppercase; }
   .markdown-rendered img { display: block; margin: 0 auto; max-width: 100%; }
   ```

## Presentation in PowerPoint

- Follow `Slides.md` slide by slide. **Visual** names the PNG to insert from `assets/figures/` or `assets/screenshots/`.
- Put the **Speaker notes** text in the notes pane.
- The sample deck uses a dark title bar with coloured titles. The suggested colours keep the charts consistent: blue `#2A78D6` for the model, orange `#EB6834` for baselines and GMP.

## Screenshots to take yourself

I couldn't run a browser from this session, so these need your hands:

1. **Dashboard**: open each file in `assets/dashboard_snapshots/` in a browser and take a full-page screenshot. They are the real pages, rendered from production on 3 Dec 2026 with inline CSS. Links between pages won't work offline. Alternatively, screenshot the live site at iporadio.geekofia.in.
   - `today.html`: the main table (Figure for Section 3.4.12 / Slide 15)
   - `ipo_monomark.html`: IPO detail page with forecast ranges
   - `models.html`: downloadable models page
   - `performance.html`: live record page
2. **Telegram / Slack**: one per-IPO message from the @iporadio channel (with the emoji markers) and the PDF attachment message. Good for Slide 15 and Section 3.4.11.
3. Optional: a terminal screenshot of `predict train` or `backtest run` output, for the implementation chapter. The sample report uses code screenshots; this report uses code listings instead, which read better.

Save them in `assets/screenshots/` and add `![[name.png]]` lines where you want them.

## Verify before submitting

- **References.** All 31 are real, well-known publications, and I wrote the details from memory. Check each one (title, volume, pages) on Google Scholar or the publisher's site before submission, and add DOIs if your department wants them.
- **Foodlink's official open (₹192).** It came from the listing day. The nightly `track run` records the official NSE open and close in the database, so confirm it with `track show` after 3 Dec.
- **Project facts.** Figures such as test counts, table counts and data volumes are as of 3 Dec 2026. If you retrain before the evaluation, re-export the data and run `make_figures.py` so the charts and the text agree. The text quotes the numbers directly; update them if they change.

## Regenerating the charts

```bash
cd ~/personal/mtech-dissertation
uv run --no-project --with matplotlib python scripts/make_figures.py      # charts and tables
for f in scripts/diagrams/*.dot; do dot -Tpng -Gdpi=200 "$f" -o "assets/figures/$(basename "${f%.dot}").png"; done
scripts/build_report.sh
```

To refresh `assets/data/` from production, run these on office2 (the commands used on 3 Dec):

- `docker compose run --rm -T -v /tmp/diss:/out app predict dataset --csv /out/dataset.csv`;
- the SQL exports of `backtest_runs` (latest), `backtest_predictions` for that run, the latest `prediction_models` row per target, and the Foodlink `predictions` and `gmp_daily` rows.

## Notes

- The data files contain only public market data and model outputs: no credentials or personal data. The dashboard HTML snapshots include a short-lived CSRF token, which is harmless offline.
- The report states the system's limits openly (no gain over GMP when GMP data is complete; long-horizon bias; small issues). Examiners usually value this. Keep it in.
