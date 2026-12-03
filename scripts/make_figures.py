"""Builds every data chart and table for the report and slides from assets/data/.

Run from the mtech-dissertation folder:
    uv run --no-project --with matplotlib python scripts/make_figures.py

Inputs (exported from the production database on 2026-12-03, see README):
    data/dataset.csv              point-in-time dataset, 501 listed IPOs
    data/backtest_run.json        walk-forward backtest run 6 (code 4f2dcfe58db1)
    data/backtest_predictions.csv every out-of-sample prediction of that run
    data/prediction_models.json   adopted model per horizon (training of 2026-12-03)
    data/foodlink_*.json          case study
Outputs: assets/figures/fig4_*.png, fig5_*.png and assets/tables/*.md
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent / "assets"
DATA, FIG, TAB = ROOT / "data", ROOT / "figures", ROOT / "tables"
FIG.mkdir(parents=True, exist_ok=True)
TAB.mkdir(parents=True, exist_ok=True)

# Validated reference palette (dataviz skill): series 1 blue, series 2 orange, neutral inks.
S1, S2 = "#2a78d6", "#eb6834"
INK, INK2, MUTED, GRID, BASE = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.edgecolor": BASE,
        "axes.labelcolor": INK2,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.titlecolor": INK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "legend.frameon": False,
        "figure.dpi": 100,
        "savefig.dpi": 220,
        "savefig.bbox": "tight",
    }
)

LABELS = {
    "listing_open": "Listing price (open)",
    "listing_close": "Listing-day close",
    "return_5": "5 sessions",
    "return_30": "30 days",
    "return_90": "3 months",
    "return_180": "6 months",
    "return_365": "12 months",
}
ORDER = list(LABELS)


def save(fig: plt.Figure, name: str) -> None:
    fig.savefig(FIG / f"{name}.png")
    plt.close(fig)
    print("figure", name)


def num(v: str) -> float | None:
    return float(v) if v not in ("", None) else None


run = json.loads((DATA / "backtest_run.json").read_text())
results = run["results"]
models = {m["target"]: m for m in json.loads((DATA / "prediction_models.json").read_text())}
with (DATA / "dataset.csv").open() as fh:
    dataset = list(csv.DictReader(fh))
with (DATA / "backtest_predictions.csv").open() as fh:
    bt_preds = list(csv.DictReader(fh))

# ---------------------------------------------------------------- Chapter 4: data
years = Counter(r["listing_date"][:4] for r in dataset)
fig, ax = plt.subplots(figsize=(7, 3.2))
xs = sorted(years)
bars = ax.bar(xs, [years[y] for y in xs], color=S1, width=0.6)
ax.bar_label(bars, padding=2, color=INK2, fontsize=9)
ax.set_title("Mainboard IPOs in the dataset, by listing year")
ax.set_ylabel("IPOs listed")
ax.grid(axis="x", visible=False)
ax.text(
    0, -0.22, "2019: Oct-Dec only; 2026: to 27 Nov. n = 501.", transform=ax.transAxes,
    color=MUTED, fontsize=8.5,
)
save(fig, "fig4_1_ipos_per_year")

gains = [g for r in dataset if (g := num(r["listing_gain_close"])) is not None]
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.hist(gains, bins=range(-60, 181, 10), color=S1, edgecolor="white", linewidth=1.5)
ax.axvline(0, color=INK2, linewidth=1.2)
ax.text(1.5, ax.get_ylim()[1] * 0.92, "issue price", color=INK2, fontsize=9)
med = sorted(gains)[len(gains) // 2]
below = sum(g < 0 for g in gains) / len(gains)
ax.set_title("Listing-day close vs issue price, %")
ax.set_xlabel("Gain on listing day (%)")
ax.set_ylabel("IPOs")
ax.grid(axis="x", visible=False)
ax.text(
    0.98, 0.9, f"n = {len(gains)}\nmedian {med:+.1f}%\n{below:.0%} closed below issue",
    transform=ax.transAxes, ha="right", va="top", color=INK, fontsize=9,
)
save(fig, "fig4_2_listing_gain_distribution")

feature_names = {
    "issue_size_cr": "Issue size",
    "sub_total": "Total subscription",
    "nifty_ret_20": "Nifty 20-session return",
    "ipo_heat_30d": "IPO-market heat (30 days)",
    "sector": "Sector",
    "gmp_pct": "GMP % of issue price",
    "pe": "P/E at issue",
    "pat_margin": "PAT margin",
    "roe": "ROE",
    "ofs_pct": "Offer for sale %",
    "revenue_cagr": "Revenue CAGR",
    "ocf_to_pat": "Operating cash flow / PAT",
    "debt_to_equity": "Debt / equity",
    "pat_cagr": "PAT CAGR",
    "sub_qib": "QIB subscription",
}
cover = {k: sum(1 for r in dataset if r[k] not in ("", None)) / len(dataset) for k in feature_names}
items = sorted(cover.items(), key=lambda kv: kv[1])
fig, ax = plt.subplots(figsize=(7, 4.6))
ax.barh([feature_names[k] for k, _ in items], [v * 100 for _, v in items], color=S1, height=0.6)
for i, (_, v) in enumerate(items):
    ax.text(v * 100 + 1, i, f"{v:.0%}", va="center", color=INK2, fontsize=8.5)
ax.set_xlim(0, 112)
ax.set_title("Feature availability across the 501 IPOs")
ax.set_xlabel("IPOs with the feature (%)")
ax.grid(axis="y", visible=False)
save(fig, "fig4_3_feature_coverage")

# ---------------------------------------------------------------- Chapter 3: walk-forward scheme
fig, ax = plt.subplots(figsize=(8, 3.0))
ax.set_xlim(0, 100)
ax.set_ylim(-0.6, 4.6)
ax.axis("off")
for i in range(4):
    y = 3.6 - i
    train_end = 40 + i * 12
    ax.add_patch(Rectangle((2, y), train_end - 2, 0.6, color=S1, alpha=0.85, lw=0))
    ax.add_patch(Rectangle((train_end + 1, y), 10, 0.6, color=S2, lw=0))
    ax.text(train_end / 2 + 1, y + 0.3, "train: outcomes observable\nbefore the test block",
            ha="center", va="center", color="white", fontsize=8)
    ax.text(train_end + 6, y + 0.3, "test 30", ha="center", va="center", color="white", fontsize=8)
    ax.text(0.5, y + 0.3, f"fold {i + 1}", ha="right", va="center", color=INK2, fontsize=8.5)
ax.annotate("", xy=(98, -0.3), xytext=(2, -0.3), arrowprops={"arrowstyle": "->", "color": INK2})
ax.text(50, -0.55, "IPOs ordered by listing date (Oct 2019 to Nov 2026)", ha="center",
        color=INK2, fontsize=9)
ax.set_title("Expanding-window walk-forward validation (no look-ahead)")
save(fig, "fig3_7_walk_forward")

# ---------------------------------------------------------------- Chapter 5: results
# 5.1 adopted model vs best baseline, MAE per horizon
fig, ax = plt.subplots(figsize=(7.5, 4.0))
ys = list(range(len(ORDER)))[::-1]
best_mae, base_mae, base_name = [], [], []
for t in ORDER:
    r = results[t]
    best_mae.append(r["kinds"][r["best"]]["mae"])
    base_mae.append(r["kinds"][r["baseline"]]["mae"])
    base_name.append(r["baseline"])
h = 0.36
ax.barh([y + h / 2 for y in ys], best_mae, height=h, color=S1, label="adopted model")
ax.barh([y - h / 2 for y in ys], base_mae, height=h, color=S2, label="best baseline")
for y, b, m, n in zip(ys, best_mae, base_mae, base_name, strict=True):
    ax.text(b + 0.6, y + h / 2, f"{b:.1f}", va="center", fontsize=8.5, color=INK)
    ax.text(m + 0.6, y - h / 2, f"{m:.1f} ({n})", va="center", fontsize=8.5, color=INK2)
ax.set_yticks(ys, [LABELS[t] for t in ORDER])
ax.set_xlim(0, max(base_mae) * 1.25)
ax.set_xlabel("Mean absolute error, percentage points (lower is better)")
ax.set_title("Out-of-sample error: adopted model vs best baseline")
ax.legend(loc="upper right")
ax.grid(axis="y", visible=False)
save(fig, "fig5_1_mae_by_horizon")

# 5.2 every candidate for the listing price
kinds = results["listing_open"]["kinds"]
items = sorted(kinds.items(), key=lambda kv: -kv[1]["mae"])
fig, ax = plt.subplots(figsize=(7, 3.8))
colors = [S1 if k == results["listing_open"]["best"] else (S2 if k in ("mean", "gmp", "valuation") else "#9bbfea") for k, _ in items]
ax.barh([k for k, _ in items], [v["mae"] for _, v in items], color=colors, height=0.6)
for i, (_, v) in enumerate(items):
    ax.text(v["mae"] + 0.3, i, f"{v['mae']:.2f}", va="center", fontsize=8.5, color=INK2)
ax.set_xlabel("MAE, percentage points (n = 355 test IPOs)")
ax.set_title("Listing-price forecast: every candidate, out of sample")
ax.grid(axis="y", visible=False)
ax.set_xlim(0, 27)
from matplotlib.patches import Patch  # noqa: E402

ax.legend(
    handles=[Patch(color=S2, label="baseline"), Patch(color="#9bbfea", label="candidate"),
             Patch(color=S1, label="adopted")],
    loc="lower right",
)
save(fig, "fig5_2_listing_models")

# 5.3 interval coverage per horizon
fig, ax = plt.subplots(figsize=(7.5, 3.8))
for y, t in zip(ys, ORDER, strict=True):
    m = models[t]
    adopted = m["adopted"]
    base = adopted.split("@")[0]
    cov80 = m["metrics"][base]["coverage"] * 100
    covad = m["metrics"][adopted]["coverage"] * 100
    ax.plot([cov80], [y], "o", color=S2, markersize=7)
    if adopted != base:
        ax.annotate("", xy=(covad, y), xytext=(cov80, y),
                    arrowprops={"arrowstyle": "->", "color": INK2, "lw": 1})
        ax.plot([covad], [y], "o", color=S1, markersize=8)
        ax.text(covad + 0.8, y, f"{covad:.0f}% ({adopted.split('@')[1]}% level)", va="center", fontsize=8.5)
        ax.text(cov80 - 0.8, y, f"{cov80:.0f}%", va="center", ha="right", fontsize=8.5, color=INK2)
    else:
        ax.text(cov80 + 0.8, y, f"{cov80:.0f}%", va="center", fontsize=8.5, color=INK2)
ax.axvspan(73, 87, color=GRID, alpha=0.5, lw=0)
ax.axvline(80, color=INK2, lw=1)
ax.text(80.3, -0.45, "target 80% (band: calibrated, within 7 points)", fontsize=8, color=INK2)
ax.set_yticks(ys, [LABELS[t] for t in ORDER])
ax.set_xlim(60, 100)
ax.set_ylim(-0.7, len(ORDER) - 0.5)
ax.set_xlabel("Share of out-of-sample outcomes inside the interval (%)")
ax.set_title("Interval coverage: nominal 80% (orange) and after widening (blue)")
ax.grid(axis="y", visible=False)
save(fig, "fig5_3_coverage")

# 5.4 predicted vs actual (listing price): GMP-implied and adopted model
lo = [r for r in bt_preds if r["target"] == "listing_open"]
by = {}
for r in lo:
    by.setdefault(r["kind"], []).append(r)
fig, axes = plt.subplots(1, 2, figsize=(9, 4.0), sharex=True, sharey=True)
for ax, kind, title, col in [
    (axes[0], "gmp", "GMP-implied gain (baseline)", S2),
    (axes[1], results["listing_open"]["best"], "Adopted model (blend+fund)", S1),
]:
    xs_ = [float(r["point"]) for r in by[kind]]
    ys_ = [float(r["actual"]) for r in by[kind]]
    ax.scatter(xs_, ys_, s=12, color=col, alpha=0.55, linewidths=0)
    ax.plot([-60, 160], [-60, 160], color=INK2, lw=1, ls="--")
    mae = results["listing_open"]["kinds"][kind]["mae"]
    ax.set_title(f"{title}\nMAE {mae:.1f}", fontsize=10.5)
    ax.set_xlabel("Predicted listing gain (%)")
    ax.set_xlim(-60, 160)
    ax.set_ylim(-60, 160)
axes[0].set_ylabel("Actual listing gain (%)")
fig.suptitle("Predicted vs actual listing gain, out of sample (n = 355)", x=0.07, ha="left",
             fontweight="bold", fontsize=12)
fig.tight_layout()
save(fig, "fig5_4_pred_vs_actual")

# 5.5 calibration of P(listing below issue)
cal = run["classifier"]["listing_open"]["calibration"]
fig, ax = plt.subplots(figsize=(5.2, 4.6))
ax.plot([0, 1], [0, 1], color=INK2, lw=1, ls="--", label="perfect calibration")
px, py, pn = zip(*cal, strict=True)
ax.plot(px, py, "-o", color=S1, lw=2, markersize=7, label="logistic model")
for x, y, n in cal:
    ax.annotate(f"n={n}", (x, y), textcoords="offset points", xytext=(6, -12), fontsize=8, color=INK2)
c = run["classifier"]["listing_open"]
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_xlabel("Predicted P(listing below issue)")
ax.set_ylabel("Observed share below issue")
ax.set_title("Reliability of P(listing below issue)")
ax.text(0.02, 0.97, f"Brier {c['brier']:.3f} vs base rate {c['base_rate_brier']:.3f}\nn = {c['n']}",
        transform=ax.transAxes, va="top", fontsize=9)
ax.legend(loc="lower right")
save(fig, "fig5_5_calibration")

# 5.6 MAE by listing year, adopted vs GMP
seg = results["listing_open"]["segments"]["year"]
best = results["listing_open"]["best"]
yrs = sorted(seg[best])
fig, ax = plt.subplots(figsize=(7, 3.4))
w = 0.36
xi = list(range(len(yrs)))
b1 = ax.bar([x - w / 2 for x in xi], [seg[best][y]["mae"] for y in yrs], w, color=S1, label="adopted model")
b2 = ax.bar([x + w / 2 for x in xi], [seg["gmp"][y]["mae"] for y in yrs], w, color=S2, label="GMP-implied")
ax.bar_label(b1, fmt="%.1f", padding=2, fontsize=8.5)
ax.bar_label(b2, fmt="%.1f", padding=2, fontsize=8.5, color=INK2)
ax.set_xticks(xi, [f"{y}\n(n={seg[best][y]['n']})" for y in yrs])
ax.set_ylabel("MAE, percentage points")
ax.set_title("Listing-price error by listing year")
ax.legend()
ax.grid(axis="x", visible=False)
save(fig, "fig5_6_mae_by_year")

# 5.7 MAE by issue size
seg = results["listing_open"]["segments"]["size"]
order = ["small (< Rs 250 Cr)", "mid (Rs 250-1,000 Cr)", "large (Rs 1,000-5,000 Cr)", "very large (> Rs 5,000 Cr)"]
order = [o for o in order if o in seg[best]]
fig, ax = plt.subplots(figsize=(7, 3.4))
xi = list(range(len(order)))
b1 = ax.bar([x - w / 2 for x in xi], [seg[best][o]["mae"] for o in order], w, color=S1, label="adopted model")
b2 = ax.bar([x + w / 2 for x in xi], [seg["gmp"][o]["mae"] for o in order], w, color=S2, label="GMP-implied")
ax.bar_label(b1, fmt="%.1f", padding=2, fontsize=8.5)
ax.bar_label(b2, fmt="%.1f", padding=2, fontsize=8.5, color=INK2)
ax.set_xticks(xi, [o.replace(" (", "\n(") + f"\nn={seg[best][o]['n']}" for o in order], fontsize=8.5)
ax.set_ylabel("MAE, percentage points")
ax.set_title("Listing-price error by issue size")
ax.legend()
ax.grid(axis="x", visible=False)
save(fig, "fig5_7_mae_by_size")

# 5.8 Foodlink case study
gmp = json.loads((DATA / "foodlink_gmp.json").read_text())
preds = [p for p in json.loads((DATA / "foodlink_predictions.json").read_text()) if p["target"] == "listing_open"]
days = {}
for g in gmp:
    days[g["gmp_date"]] = g["gmp"]
fig, axes = plt.subplots(2, 1, figsize=(8, 6.2), sharex=True)
gx = [datetime.fromisoformat(d) for d in days]
axes[0].plot(gx, list(days.values()), "-o", color=S1, lw=2, markersize=4)
axes[0].set_title("Foodlink F&B: grey-market premium (unofficial), Rs per share")
axes[0].set_ylabel("GMP (Rs)")
px = [datetime.fromisoformat(p["predicted_at"]) for p in preds]
axes[1].fill_between(px, [p["low"] for p in preds], [p["high"] for p in preds], step="post", color=S1, alpha=0.2, lw=0, label="80% interval")
axes[1].step(px, [p["expected"] for p in preds], where="post", color=S1, lw=2, label="forecast")
actual = (192.00 / 191 - 1) * 100
axes[1].axhline(actual, color=S2, lw=1.5, label=f"actual open Rs 192 ({actual:+.1f}%)")
axes[1].axhline(0, color=INK2, lw=0.8)
axes[1].set_ylabel("Listing gain (%)")
axes[1].set_title("Listing-price forecast, each daily run")
axes[1].legend(loc="upper right", fontsize=8.5)
axes[1].annotate("blend model adopted\n(GMP weight learned)", xy=(datetime(2026, 11, 30, 15, 27), 1.0),
                 xytext=(datetime(2026, 11, 24), -30), fontsize=8.5, color=INK2,
                 arrowprops={"arrowstyle": "->", "color": INK2})
axes[1].set_xlim(datetime(2026, 11, 18, 12), datetime(2026, 12, 3, 12))
axes[1].annotate("pooled conformal margin\n(+/-35 points, later fixed)", xy=(datetime(2026, 11, 30, 14, 40), 75),
                 xytext=(datetime(2026, 11, 22), 55), fontsize=8.5, color=INK2,
                 arrowprops={"arrowstyle": "->", "color": INK2})
import matplotlib.dates as mdates  # noqa: E402
axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
fig.tight_layout()
save(fig, "fig5_8_foodlink_case")

# ---------------------------------------------------------------- tables
def md(rows: list[list[str]], head: list[str]) -> str:
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out) + "\n"


rows = []
for t in ORDER:
    r = results[t]
    b, base = r["kinds"][r["best"]], r["kinds"][r["baseline"]]
    rows.append([
        LABELS[t], r["best"], str(b["n"]), f"{b['mae']:.2f}", f"{base['mae']:.2f} ({r['baseline']})",
        f"{(1 - b['mae'] / base['mae']) * 100:.0f}%", f"{b['rmse']:.2f}", f"{b['bias']:+.2f}",
        f"{b['directional_accuracy']:.0%}", f"{b['coverage']:.0%}",
    ])
(TAB / "table5_1_backtest_summary.md").write_text(md(rows, [
    "Horizon", "Adopted kind", "n", "MAE", "Best baseline MAE", "Reduction", "RMSE", "Bias", "Direction", "80% coverage"]))

rows = []
for k, v in sorted(results["listing_open"]["kinds"].items(), key=lambda kv: kv[1]["mae"]):
    rows.append([k, f"{v['mae']:.2f}", f"{v['rmse']:.2f}", f"{v['bias']:+.2f}", f"{v['directional_accuracy']:.0%}",
                 f"{v.get('loss_precision') or 0:.0%} / {v.get('loss_recall') or 0:.0%}", f"{v['coverage']:.0%}", f"{v['width']:.1f}"])
(TAB / "table5_2_listing_candidates.md").write_text(md(rows, [
    "Model", "MAE", "RMSE", "Bias", "Direction", "Loss precision / recall", "80% coverage", "Interval width"]))

rows = []
for t in ORDER:
    m = models[t]
    adopted = m["adopted"]
    base = adopted.split("@")[0]
    rows.append([LABELS[t], adopted, f"{m['metrics'][base]['coverage']:.0%}", f"{m['metrics'][adopted]['coverage']:.0%}",
                 f"{m['metrics'][base]['width']:.1f}", f"{m['metrics'][adopted]['width']:.1f}", f"{m['metrics'][adopted]['mae']:.2f}"])
(TAB / "table5_3_interval_widening.md").write_text(md(rows, [
    "Horizon", "Adopted", "Coverage at 80% level", "Coverage adopted", "Width at 80%", "Width adopted", "MAE"]))

lr = run["extras"]["listing_rules"]["after_close"]
rows = [[k, str(v["n"]), f"{v['mean_gain']:+.1f}%", f"{v['median_gain']:+.1f}%", f"{v['p10_gain']:+.1f}%", f"{v['below_issue_share']:.0%}"]
        for k, v in lr.items()]
(TAB / "table5_4_listing_rules.md").write_text(md(rows, ["Label", "IPOs", "Mean gain", "Median gain", "10th percentile", "Listed below issue"]))
print("tables written")
