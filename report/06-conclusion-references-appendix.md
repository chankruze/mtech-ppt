<p style="text-align:center; font-size:16pt;"><b>CHAPTER 6: CONCLUSION AND FUTURE SCOPE</b></p>

## 6.1 CONCLUSION

This pre-dissertation work designed, built and evaluated **IPO Radar**, an automated research platform that produces probabilistic forecasts for Indian mainboard IPOs from public data. The main conclusions are as follows.

1. **An auditable pipeline is feasible without an official API.** The system collects from BSE, SEBI, NSE archives and InvestorGain within each source's rules, keeps every raw response, and reconciles conflicting values with an explicit source hierarchy. It has assembled 501 historical IPOs, 3.7 million price bars, 238,000 indexed RHP pages and 130,000 extracted financial facts.
2. **Financial statements can be extracted from offer documents and verified automatically.** 94.3% of 7,315 identity checks pass. The failures expose genuine document errors or extraction gaps, and the affected facts are never used.
3. **The adopted models beat every baseline at every horizon, out of sample.** For the listing price, the MAE is 12.89 points against 14.82 for the GMP-implied gain (13% lower), with 86% directional accuracy and calibrated intervals. The probability of listing below issue scores a Brier score of 0.124, against 0.157 for the base rate.
4. **The evaluation reports its own limits.**
   - The advantage over GMP comes mainly from IPOs without a GMP quote. For 2025–26 listings, where GMP is complete, the model's point forecast is no better than GMP's.
   - Forecasts beyond three months are systematically optimistic. They are labelled *biased* and excluded from decisions.
   - Small issues are forecast slightly worse than by GMP.
5. **Corrections are made only when an out-of-sample test supports them.**
   - Interval widening restored coverage at 3 and 6 months (from 72% to 82% and 79%), so it was adopted.
   - Platt scaling did not improve the Brier score, so it was rejected.
6. **Look-ahead must be engineered out.** Training only on outcomes that were observable before each test block changed the long-horizon results noticeably. Published results that use random splits are likely to be optimistic for the same reason.
7. **The system runs as a service.** It delivers daily reports with charts, per-IPO messages, an authenticated dashboard, weekly and monthly accuracy reports, and exportable models, on a 2008-era server without NumPy.

The work shows that, for IPO forecasting, careful data engineering and honest evaluation matter as much as the choice of model. A simple model with calibrated uncertainty and a measured track record is more useful to an investor than a complex model whose accuracy was never tested on new issues.

## 6.2 FUTURE SCOPE

The following directions are planned for the dissertation phase:

- **Better loss probabilities.** The classifier is over-confident above 50%. Next steps:
  - try isotonic regression and calibration on longer windows;
  - add features that describe GMP near zero (as in the Foodlink case);
  - evaluate with log loss and reliability curves on a larger live sample.
- **Handling market drift.**
  - Weight recent IPOs more heavily, or use rolling instead of expanding windows.
  - Add an explicit regime indicator.
  - Use adaptive conformal inference, which updates the interval level online as coverage errors occur, instead of choosing the level weekly.
- **Long-horizon models.** Reduce the optimism bias at 6–12 months with market-adjusted (excess) return targets, sector index performance, quarterly results after listing, and lock-in expiry events.
- **Quarterly results.** Parse the XBRL results filings that the system already archives, track revenue and profit changes after listing, and alert on significant changes.
- **More features where data allows.** Category-wise subscription (QIB, NII, retail) for recent IPOs; sector classification for all IPOs (currently 46%); anchor investor quality; and the full peer set from each RHP.
- **Non-linear models under the same rules.** Evaluate gradient boosting and random forests with the same walk-forward folds and adoption rule. Accept them only if they beat the current models out of sample, and keep exporting interpretable artifacts.
- **Explainability.** Show per-IPO feature contributions (linear terms and quantile-line terms) in the dashboard and report, so a reader can see why a forecast differs from GMP.
- **SME IPOs and BSE-only listings.** Extend the pipeline to the SME segment, which has different dynamics and less data, and to IPOs listed only on BSE (prices currently come from NSE).
- **Live evaluation.** Accumulate several months of live forecasts, compare the live record with the backtest, and report both in the final dissertation.
- **OCR for scanned pages.** Add OCR for financial statements that exist only as scanned images, while keeping the same verification rules.

<div style="page-break-after: always;"></div>

<p style="text-align:center; font-size:16pt;"><b>REFERENCES</b></p>

[1] J. R. Ritter, "The long-run performance of initial public offerings," *The Journal of Finance*, vol. 46, no. 1, pp. 3–27, 1991.

[2] K. Rock, "Why new issues are underpriced," *Journal of Financial Economics*, vol. 15, no. 1–2, pp. 187–212, 1986.

[3] R. G. Ibbotson, "Price performance of common stock new issues," *Journal of Financial Economics*, vol. 2, no. 3, pp. 235–272, 1975.

[4] T. Loughran and J. R. Ritter, "The new issues puzzle," *The Journal of Finance*, vol. 50, no. 1, pp. 23–51, 1995.

[5] A. Ljungqvist, "IPO underpricing," in *Handbook of Empirical Corporate Finance*, vol. 1, B. E. Eckbo, Ed. Amsterdam: Elsevier, 2007, pp. 375–422.

[6] G. Löffler, P. F. Panther, and E. Theissen, "Who knows what when? The information content of pre-IPO market prices," *Journal of Financial Intermediation*, vol. 14, no. 4, pp. 466–484, 2005.

[7] F. Cornelli, D. Goldreich, and A. Ljungqvist, "Investor sentiment and pre-IPO markets," *The Journal of Finance*, vol. 61, no. 3, pp. 1187–1216, 2006.

[8] C. Krishnamurti and P. Kumar, "The initial listing performance of Indian IPOs," *Managerial Finance*, vol. 28, no. 2, pp. 39–51, 2002.

[9] S. Ghosh, "Underpricing of initial public offerings: The Indian experience," *Emerging Markets Finance and Trade*, vol. 41, no. 6, pp. 45–57, 2005.

[10] S. Sahoo and P. Rajib, "After market pricing performance of initial public offerings (IPOs): Indian IPO market 2002–2006," *Vikalpa*, vol. 35, no. 4, pp. 27–43, 2010.

[11] S. S. Deb and V. B. Marisetty, "Information content of IPO grading," *Journal of Banking & Finance*, vol. 34, no. 9, pp. 2294–2305, 2010.

[12] S. Neupane and S. S. Poshakwale, "Transparency in IPO mechanism: Retail investors' participation, IPO pricing and returns," *Journal of Banking & Finance*, vol. 36, no. 7, pp. 2064–2076, 2012.

[13] B. Reber, B. Berry, and S. Toms, "Predicting mispricing of initial public offerings," *Intelligent Systems in Accounting, Finance and Management*, vol. 13, no. 1, pp. 41–59, 2005.

[14] D. Quintana, C. Luque, and P. Isasi, "Evolutionary rule-based system for IPO underpricing prediction," in *Proc. Genetic and Evolutionary Computation Conference (GECCO)*, 2005, pp. 983–989.

[15] B. Baba and G. Sevil, "Predicting IPO initial returns using random forest," *Borsa Istanbul Review*, vol. 20, no. 1, pp. 13–23, 2020.

[16] A. E. Hoerl and R. W. Kennard, "Ridge regression: Biased estimation for nonorthogonal problems," *Technometrics*, vol. 12, no. 1, pp. 55–67, 1970.

[17] R. Koenker and G. Bassett, "Regression quantiles," *Econometrica*, vol. 46, no. 1, pp. 33–50, 1978.

[18] V. Vovk, A. Gammerman, and G. Shafer, *Algorithmic Learning in a Random World*. New York: Springer, 2005.

[19] Y. Romano, E. Patterson, and E. Candès, "Conformalized quantile regression," in *Advances in Neural Information Processing Systems 32 (NeurIPS)*, 2019.

[20] J. Platt, "Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods," in *Advances in Large Margin Classifiers*, A. Smola et al., Eds. MIT Press, 1999, pp. 61–74.

[21] G. W. Brier, "Verification of forecasts expressed in terms of probability," *Monthly Weather Review*, vol. 78, no. 1, pp. 1–3, 1950.

[22] T. Gneiting and A. E. Raftery, "Strictly proper scoring rules, prediction, and estimation," *Journal of the American Statistical Association*, vol. 102, no. 477, pp. 359–378, 2007.

[23] C. Bergmeir and J. M. Benítez, "On the use of cross-validation for time series predictor evaluation," *Information Sciences*, vol. 191, pp. 192–213, 2012.

[24] M. López de Prado, *Advances in Financial Machine Learning*. Hoboken, NJ: Wiley, 2018.

[25] A. N. Angelopoulos and S. Bates, "Conformal prediction: A gentle introduction," *Foundations and Trends in Machine Learning*, vol. 16, no. 4, pp. 494–591, 2023.

[26] A. Niculescu-Mizil and R. Caruana, "Predicting good probabilities with supervised learning," in *Proc. 22nd International Conference on Machine Learning (ICML)*, 2005, pp. 625–632.

[27] Z. Ji et al., "Survey of hallucination in natural language generation," *ACM Computing Surveys*, vol. 55, no. 12, pp. 1–38, 2023.

[28] Securities and Exchange Board of India, *SEBI (Issue of Capital and Disclosure Requirements) Regulations, 2018*. Mumbai: SEBI, 2018.

[29] P. Lewis et al., "Retrieval-augmented generation for knowledge-intensive NLP tasks," in *Advances in Neural Information Processing Systems 33 (NeurIPS)*, 2020.

[30] J. R. Ritter and I. Welch, "A review of IPO activity, pricing, and allocations," *The Journal of Finance*, vol. 57, no. 4, pp. 1795–1828, 2002.

[31] Securities and Exchange Board of India, *SEBI (Listing Obligations and Disclosure Requirements) Regulations, 2015*. Mumbai: SEBI, 2015.

<div style="page-break-after: always;"></div>

<p style="text-align:center; font-size:16pt;"><b>APPENDIX</b></p>

### A. Command-line interface (selected commands)

| Command | Purpose |
|---|---|
| `discover [-s bse\|investorgain\|sebi]` | Discover and reconcile IPOs |
| `documents fetch \| index` | Download and index offer documents |
| `financials extract \| verify \| metrics` | Extract, verify and compute financials |
| `valuation show --ipo <id>` | Sector-aware valuation against peers |
| `gmp collect \| show` | Collect and analyse GMP (unofficial) |
| `history listings \| backfill` | Historical universe and backfill |
| `prices backfill` | NSE bhavcopies and index closes |
| `predict dataset [--csv] \| train \| run \| show` | Dataset, training, forecasts |
| `strategy assess \| show` | Rules-based strategy assessments |
| `backtest run \| show \| live` | Reproducible walk-forward backtest |
| `daily run \| report [--send]` | Daily pipeline and report |
| `track run \| show`, `alerts run`, `watch add\|remove\|list` | Outcomes, alerts, watchlist |
| `performance weekly \| monthly` | Model-performance reports |
| `models export` | Export model artifacts |

### B. Production schedule (IST)

| Time | Job |
|---|---|
| 14:30 daily (catch-up 16:30, 19:30) | `daily run`: discovery, GMP, subscriptions, documents, financials, offer, AI queue, predictions, strategy, report |
| 11:00, 13:00, 17:30 Mon–Fri | Subscription snapshots |
| 11:30, 16:00, 22:30 | GMP collection (unofficial) |
| 20:00 | NSE prices, outcome tracking, watchlist alerts |
| 23:00 | Forecasts and strategy assessments |
| 07:00–22:00 every 3 h | NSE announcements |
| 02:00 | Historical backfill (40 IPOs, 8 s between requests) |
| Sunday 08:30 | Prune offer-document PDFs older than 6 months after listing |
| Sunday 09:00 | Retrain, backtest, weekly performance report |
| 1st of month 09:15 | Monthly performance report |

### C. Model artifact format (`ipo-radar-model/1`, abridged)

```json
{
  "format": "ipo-radar-model/1",
  "target": "listing_open",
  "kind": "blend+fund",
  "features": ["gmp_pct", "gmp_change_3", "sub_total", "issue_size_cr", "...", "roe"],
  "feature_notes": {"gmp_pct": "...", "...": "..."},
  "output": "percent vs the issue price: (expected, low, high), low-high = 80% interval",
  "params": {
    "preprocessor": "... means, scales, missing indicators ...",
    "lines": "... 10th / 50th / 90th percentile coefficients ...",
    "conformal_margins": {"gmp": "...", "no_gmp": "..."},
    "gmp_weight": 1.0,
    "residual_low": "...", "residual_high": "...", "min_width_share": 0.5
  },
  "metrics": {"blend+fund": {"mae": "...", "coverage": "..."}, "...": "..."},
  "calibration": "calibrated",
  "trained_at": "2026-12-03T...",
  "dataset_hash": "...",
  "code_version": "4f2dcfe58db1",
  "disclaimer": "Research material ... not investment advice ..."
}
```

<small>Values shown as "..." are elided; the full file holds every coefficient. The standalone `predictor.py` (standard library only) reads this file and reproduces the deployed forecast.</small>

### D. Source code and reproducibility

- Repository: private Git repository (GitHub), 98 merged pull requests, Conventional Commits.
- Every figure in Chapter 5 is regenerated by `scripts/make_figures.py` from the exported backtest run and dataset (see the accompanying `assets/data/` folder).

<div style="page-break-after: always;"></div>

<p style="text-align:center; font-size:16pt;"><b>PLAGIARISM CERTIFICATE</b></p>

*(Attach the originality report issued by the institution here.)*
