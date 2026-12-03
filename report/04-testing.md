<p style="text-align:center; font-size:16pt;"><b>CHAPTER 4: TESTING</b></p>

## 4.1 TESTING STRATEGY

Testing in this project has two goals:

1. Show that the software does what it should, as in any software project.
2. Show that the **evaluation itself is trustworthy**: no future data leaks into features or training, results are reproducible, and outputs cannot overstate certainty.

The strategy has six parts.

**Unit tests (594 tests).** Pure logic is tested without a database:

- value parsers (Indian digit grouping, ₹ crore and lakh, price bands, dates);
- name normalisation and reconciliation tolerances;
- table extraction on stored fixture pages from real RHPs;
- verification identities;
- financial metrics and valuation rules;
- GMP analytics;
- model fitting and walk-forward folds;
- forecast scenarios;
- strategy rules;
- LLM guardrails and citation checks;
- chart rendering;
- authentication helpers.

**Integration tests (200 tests).** Services are tested against a real PostgreSQL database created for each test session:

- ingestion and idempotence;
- every collector's storage path, using recorded HTTP responses (the `respx` mock transport), so tests never contact real websites;
- migrations (downgrade and upgrade round trip);
- training, backtests, predictions, tracking, reports, notifications and the web application, including the write endpoints.

**Leakage and evaluation tests.** Dedicated tests check four properties:

- features cannot change when post-listing data is added;
- the IPO-market heat feature uses only listings strictly before the IPO;
- walk-forward folds train only on outcomes observable before each test block;
- an evaluation never trains on the future.

**Reproducibility tests.** These check two things:

- a backtest run stores everything needed to reproduce it (code version, dataset hash, configuration and every prediction), and the same data and code give the same numbers;
- an exported model artifact predicts exactly like the live model, for every model kind.

**Safety tests.** These cover how the system talks and how it accesses sources:

- HTTP 401/403/429 and CAPTCHA pages stop a source without retry;
- secrets never appear in logs or object representations;
- forecasts never use certainty language;
- the strategy engine never approves every IPO;
- old or unforecast listings send no message;
- write endpoints need a CSRF token and the same origin, and "send now" is throttled.

**Static analysis.** `ruff` (lint and format) and `mypy --strict` run on every commit through pre-commit hooks. A change is merged only after the full test suite, ruff and mypy pass.

**Model validation.** Separately from the software tests, every model is validated with expanding-window walk-forward evaluation (Section 3.4.3). The minimum training size is 120 observable outcomes and the test blocks contain 30 IPOs. The reported metrics are:

- MAE, RMSE, bias and directional accuracy;
- loss precision and recall;
- 80% interval coverage and width;
- pinball loss;
- for the classifier, the Brier score, log loss and calibration bins.

*Table 4.1: Test suite composition*

| Suite | Files | Tests | Database |
|---|---|---|---|
| Unit | 55 | 594 | No |
| Integration | 36 | 200 | PostgreSQL (per session) |
| **Total** | **91** | **794** | |

## 4.2 TEST CASES AND OUTCOMES

*Table 4.2: Representative test cases and outcomes*

| # | Test case (test function) | Input / scenario | Expected result | Outcome |
|---|---|---|---|---|
| 1 | `test_access_denied_statuses_stop_without_retry` | Source returns 403 | No retry; source stopped for the run; run marked partial | Pass |
| 2 | `test_captcha_pages_are_treated_as_access_denied` | 200 response containing a CAPTCHA page | Treated as access denied | Pass |
| 3 | `test_identical_bodies_are_stored_once` | Same response body fetched twice | One snapshot body (content-addressed) | Pass |
| 4 | `test_indian_grouping_and_private_use_placeholder` | "1,23,45,678" and "₹[●]" in an RHP | Parsed as 12,345,678; placeholder stays missing | Pass |
| 5 | `test_per_share_values_are_never_scaled` | EPS in a table titled "₹ in million" | EPS not multiplied by the table scale | Pass |
| 6 | `test_income_identity_holds_within_each_pl_table` | Real RHP fixture pages | Revenue + other income = total income in every column | Pass |
| 7 | `test_failed_inputs_are_never_used_and_conflicts_are_flagged` | Metric whose input fact failed verification | Metric marked insufficient, conflict flagged | Pass |
| 8 | `test_lenders_never_use_ev_multiples` | Bank IPO | Valuation uses P/E and P/B, never EV/EBITDA | Pass |
| 9 | `test_recent_ipo_heat_uses_listings_strictly_before` | IPO listed on day *d* | Heat feature uses only listings before *d* | Pass |
| 10 | `test_folds_train_only_on_outcomes_observable_before_the_test_block` | 12-month target, test block in month *m* | Training excludes IPOs listed less than 12 months before *m* | Pass |
| 11 | `test_crossing_quantile_lines_never_give_a_zero_width_interval` | Unusual inputs where quantile lines cross | Interval falls back to held-out residuals; width > 0 | Pass |
| 12 | `test_the_narrowest_level_that_restores_coverage_is_chosen` | 80% interval covers < 75% out of sample | 85% or 90% level adopted only if coverage ≥ 78% and MAE cost ≤ 5% | Pass |
| 13 | `test_platt_calibration_tames_overconfident_probabilities` | Synthetic over-confident scores | Platt-scaled probabilities are less extreme | Pass |
| 14 | `test_an_exported_model_predicts_exactly_like_the_live_one` | Every model kind exported to JSON | Standalone predictor reproduces live predictions exactly | Pass |
| 15 | `test_backtest_run_is_stored_with_everything_needed_to_reproduce_it` | Backtest on a test database | Code SHA, dataset hash, config and predictions stored | Pass |
| 16 | `test_no_certainty_language` | Forecast wording checker on sample texts | "high confidence" and "guaranteed" are rejected; interval wording passes | Pass |
| 17 | `test_the_engine_never_approves_every_ipo` | 300 random synthetic evidence sets | Fewer than half are *favourable* | Pass |
| 18 | `test_outcomes_are_recorded_once_observable_and_never_overwritten` | Price data arriving over several nights | Each horizon recorded once, never changed | Pass |
| 19 | `test_backfilled_or_unforecast_listings_send_no_message` | Old listing found in a backfill | No notification sent | Pass |
| 20 | `test_watch_and_unwatch_need_a_csrf_token_and_same_origin` | POST without token / from another origin | Rejected (403) | Pass |
| 21 | `test_send_now_is_throttled` | Two "send now" requests within 5 minutes | Only the first is sent; the second is asked to wait | Pass |
| 22 | `test_secrets_never_appear_in_repr_or_dump` | Settings object with bot token | Token masked in repr, dump and logs | Pass |

**Defects found by testing and live validation.** Several real defects were found and fixed during development. Each fix came with a regression test:

- **Look-ahead in folds.** Long-horizon outcomes were used before they were observable (test 10).
- **Zero-width intervals.** Crossing quantile lines produced a zero-width interval for one IPO (test 11). In another case, one interval end equalled the forecast.
- **Pooled margin.** A pooled conformal margin of ±35 points widened every interval. It was replaced by group-wise margins.
- **Notification spam.** The first outcome-tracking run announced 132 historical listings. Recency and forecast gating were added (test 19), plus Telegram pacing.
- **Extraction errors.** Pro forma and subsidiary statements were being compared with restated issuer statements. Quotation lines and dates were being read as amounts.
- **Broken fundamentals.** A daily-report figure showed headline financials as unverified, because a query dropped the verification status.

**Test run.** The full suite (794 tests) passes on the release used for the results in Chapter 5 (commit `4f2dcfe`). The integration tests run against PostgreSQL 16, and the whole suite takes about 16 minutes on the development machine.

### 4.2.1 System outputs as test evidence

Figures 4.1 and 4.2 show a daily report produced by the deployed system on 3 December 2026.

- **The overview page** lists new, open and upcoming IPOs, the pipeline status (here *partial*: one step timed out after 3 attempts and was reported, not hidden) and the AI jobs awaiting approval.
- **The per-IPO page** shows the GMP chart, the forecast chart (80% intervals as bars, the expected value as a dot, the GMP-implied gain as a diamond), and the evidence with its sources and freshness.

![[daily_report_overview.png]]

*Figure 4.1: Sample daily report, overview page (PDF, 3 December 2026)*

![[daily_report_charts.png]]

*Figure 4.2: Sample daily report, per-IPO charts and evidence*

<div style="page-break-after: always;"></div>
