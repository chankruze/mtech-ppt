<p style="text-align:center; font-size:16pt;"><b>CHAPTER 5: RESULTS AND EVALUATION</b></p>

## 5.1 RESULTS

All model results in this chapter come from **backtest run 6**, executed on 3 December 2026 with code version `4f2dcfe58db1` on dataset hash `234e21d08e3f`. It covers 501 IPOs listed up to 27 November 2026, with a minimum of 120 observable training outcomes and test blocks of 30 IPOs. **Every figure is out of sample.** The adopted models and interval levels come from the training run of the same day.

### 5.1.1 Data collected by the platform

*Table 5.1: Data collected by the platform (production database, 3 December 2026)*

| Data | Rows |
|---|---|
| IPOs tracked (mainboard, Oct 2019 →) | 514 |
| Offer documents registered (DRHP, RHP, addenda) | 841 |
| PDF pages indexed | 238,487 |
| Financial facts extracted | 129,888 |
| Verification checks (passed) | 7,315 (6,897, 94.3%) |
| Financial metrics computed | 6,701 |
| GMP: daily rows / intraday ticks (unofficial) | 961 / 8,270 |
| Subscription snapshots | 1,199 |
| NSE price bars (equities) / trading days | 3,702,707 / 1,871 |
| Index bars | 196,221 |
| Forecasts stored / strategy assessments | 1,029 / 975 |
| Outcomes tracked (write-once) | 653 |
| Backtest predictions stored (6 runs) | 52,391 |
| Corporate announcements stored | 143 |
| Notification attempts logged | 283 |

### 5.1.2 Forecast accuracy per horizon

Table 5.2 and Figure 5.1 compare each horizon's adopted model with the best of the three baselines. **The adopted model beats every baseline at every horizon.** The margin is largest at 5 sessions (25% lower MAE than the best baseline) and 30 days (19%), and smallest at 3 months (4%).

*Table 5.2: Walk-forward backtest summary per horizon (out of sample)*

| Horizon | Adopted kind | n | MAE | Best baseline MAE | Reduction | RMSE | Bias | Direction | 80% coverage |
|---|---|---|---|---|---|---|---|---|---|
| Listing price (open) | blend+fund | 355 | 12.89 | 14.82 (gmp) | 13% | 20.28 | +0.72 | 86% | 88% |
| Listing-day close | blend+fund | 355 | 14.64 | 16.62 (gmp) | 12% | 22.19 | +0.69 | 81% | 87% |
| 5 sessions | blend | 353 | 19.91 | 26.65 (valuation) | 25% | 29.52 | −0.16 | 77% | 83% |
| 30 days | blend | 348 | 24.68 | 30.62 (mean) | 19% | 34.34 | −2.51 | 72% | 82% |
| 3 months | quantile | 273 | 37.11 | 38.49 (valuation) | 4% | 48.86 | +7.12 | 67% | 72% → 82%* |
| 6 months | quantile | 205 | 43.03 | 47.03 (valuation) | 9% | 54.39 | **+18.33** | 63% | 72% → 79%* |
| 12 months | quantile | 145 | 59.13 | 66.38 (mean) | 11% | 72.77 | **+26.66** | 48% | 75% |

<small>MAE, RMSE and bias are in percentage points of return against the issue price. *Direction* is the share of IPOs where the sign of the forecast (gain or loss) was right. \*After interval widening (Section 5.1.4).</small>

![[fig5_1_mae_by_horizon.png]]

*Figure 5.1: Out-of-sample error, adopted model vs best baseline, per horizon*

The table shows three things:

- **Short horizons are useful.** For the listing price, the adopted model's error is 12.9 points with 86% directional accuracy, and its 80% interval held 88% of outcomes (slightly conservative). Bias is below one point.
- **Long horizons are biased.** At 6 and 12 months the model still beats the mean on MAE, but its errors are systematically positive: the forecasts are too optimistic by 18 and 27 points on average. At 12 months the directional accuracy is 48%, no better than chance. This matches the *new issues puzzle* in the literature [1], [4]. It is also consistent with a regime change: most long-horizon training outcomes come from the 2020–21 boom, while the test IPOs are from 2023–25. These horizons are labelled **biased**, displayed with that label, and **not used** as evidence by the strategy engine.
- **Error grows with horizon.** MAE rises from 13 points at listing to 59 points at 12 months. This reflects the real uncertainty of post-listing returns, not a defect of the model.

### 5.1.3 Model comparison for the listing price

Table 5.3 and Figure 5.2 list every candidate for the listing price.

*Table 5.3: Listing-price candidates, out of sample (n = 355)*

| Model | MAE | RMSE | Bias | Direction | Loss precision / recall | 80% coverage | Interval width |
|---|---|---|---|---|---|---|---|
| **blend+fund** (adopted) | **12.89** | **20.28** | +0.72 | 86% | 68% / 45% | 88% | 59.9 |
| blend | 12.89 | 20.27 | +0.72 | 85% | 67% / 45% | 87% | 60.1 |
| gmp (baseline) | 14.82 | 24.00 | +0.32 | 86% | 87% / 30% | 78% | 42.9 |
| quantile | 16.23 | 22.40 | −1.66 | 82% | 48% / 72% | 84% | 66.0 |
| quantile+fund | 16.91 | 23.24 | −2.11 | 82% | 48% / 70% | 87% | 80.9 |
| ridge | 18.21 | 23.95 | +1.77 | 82% | 48% / 69% | 75% | 51.3 |
| ridge+fund | 18.47 | 24.01 | +1.36 | 81% | 47% / 69% | 79% | 74.1 |
| valuation (baseline) | 21.90 | 29.53 | +1.71 | 80% | 67% / 6% | 74% | 58.5 |
| mean (baseline) | 22.93 | 29.63 | +5.65 | 79% | – / 0% | 75% | 55.1 |

![[fig5_2_listing_models.png]]

*Figure 5.2: Listing-price forecast, every candidate model, out of sample*

Observations:

1. The **GMP-implied gain is a strong baseline**. It beats ridge and plain quantile regression on MAE, confirming the pre-IPO market literature [6], [7].
2. The **blend** model is the only candidate that beats GMP. The quantile model alone gives GMP too little weight, because GMP is missing for most training IPOs. The blend learns the weight on held-out data, and currently chooses 1.0.
3. **Fundamentals add almost nothing at the listing horizon.** *blend+fund* and *blend* differ only in the second decimal. *ridge+fund* and *quantile+fund* are worse than their market-only versions. This is why fundamentals are selected per horizon.
4. **Loss detection trades precision for recall.** GMP rarely predicts a loss (recall 30%), but is usually right when it does (precision 87%). The quantile models catch more losses (recall about 70%) with more false alarms.

### 5.1.4 Interval calibration

Figure 5.3 shows the share of out-of-sample outcomes inside each horizon's interval.

- Up to 30 days, the 80% intervals are calibrated or slightly conservative (82–88%).
- At **3 and 6 months the 80% intervals held only 72%** of outcomes, below the 75% floor, so the widening rule tried the 85% and 90% conformity levels.

*Table 5.4: Interval widening for undercovering horizons (training evaluation, 3 December 2026)*

| Horizon | Adopted | Coverage at 80% level | Coverage adopted | Width at 80% | Width adopted | MAE |
|---|---|---|---|---|---|---|
| 3 months | quantile@90 | 72% | **82%** | 110.3 | 133.9 | 37.11 (unchanged) |
| 6 months | quantile@85 | 72% | **79%** | 173.9 | 184.0 | 43.03 (unchanged) |
| 12 months | quantile | 75% | 75% | 221.2 | 221.2 | 59.13 |

![[fig5_3_coverage.png]]

*Figure 5.3: 80% interval coverage before (orange) and after widening (blue)*

How to read Table 5.4:

- **Coverage was restored.** For 3 months it rose from 72% to 82% (90% level). For 6 months it rose from 72% to 79% (85% level).
- **The point forecast did not change**, because widening only changes the margin.
- **The cost is wider intervals.** The 3-month interval is 21% wider.
- **No widening at 12 months.** Its coverage (75%) is at the floor, so it was left unchanged.

This is a deliberate, measured correction for market drift rather than an assumption that conformal guarantees hold.

### 5.1.5 Probability of listing below issue

*Table 5.5: Probability calibration: logistic vs Platt scaling (out of sample, n = 355)*

| Target | Base-rate Brier | Logistic Brier | Platt-scaled Brier | Adopted |
|---|---|---|---|---|
| Listing price below issue | 0.157 | **0.124** | 0.136 | logistic |
| Listing-day close below issue | 0.194 | **0.150** | 0.156 | logistic |

The logistic model clearly beats the base rate: its Brier score is 21% lower for the listing price, and 23% lower for the close. At a 50% threshold, it flags 65 IPOs, with a precision of 55% and a recall of 54%.

The reliability diagram (Figure 5.5) shows the probabilities are well calibrated below about 30%, where 247 of the 355 IPOs lie. Above 50% they are **over-confident**: IPOs given about 69% listed below issue only 45% of the time.

Platt scaling was tested because of this over-confidence, and because of the live Foodlink case (Section 5.1.8). It **did not improve** the out-of-sample Brier score for either target, so it was **not adopted**. The likely reasons:

- logistic regression is already a probabilistic model [26];
- the calibration subset (the last 20% of each window) is small.

This negative result is reported because it shows the selection procedure working as intended.

![[fig5_5_calibration.png]]

*Figure 5.5: Reliability diagram of P(listing below issue)*

### 5.1.6 Predicted vs actual

Figure 5.4 plots the GMP-implied gain and the adopted model's forecast against the actual listing gain.

- **The GMP panel.** It shows a vertical column of points at about +26%. These are IPOs with no GMP quote, where the baseline falls back to the training mean. Outcomes in that column range from −13% to +147%.
- **The adopted model.** It spreads those IPOs according to their other features (subscription, IPO-market heat, issue size). This is where most of its advantage comes from.

![[fig5_4_pred_vs_actual.png]]

*Figure 5.4: Predicted vs actual listing gain, out of sample (n = 355)*

### 5.1.7 Segment analysis: where the model helps and where it doesn't

![[fig5_6_mae_by_year.png]]

*Figure 5.6: Listing-price error by listing year*

Figure 5.6 shows the most important limitation of the headline result:

- **In 2023 and 2024**, many IPOs lacked GMP data. There the adopted model's MAE (19.4 and 21.7) is well below GMP's (25.7 and 26.3).
- **In 2025 and 2026**, GMP is available for nearly every IPO. There the two are **practically equal**: 7.6 vs 7.0 in 2025, and 7.5 vs 7.6 in 2026. The model is slightly worse than GMP in 2025.

The 13% overall improvement therefore comes mainly from IPOs without a GMP quote. When a quote exists, the learned blend weight of 1.0 makes the median equal the GMP-implied gain. In that case the model's contribution is its calibrated interval and loss probability, not a better point estimate.

The same pattern appears by issue size (Figure 5.7). The model is better than GMP for mid, large and very large issues. For **small issues (below ₹250 crore) it is worse: 17.1 vs 15.4**.

![[fig5_7_mae_by_size.png]]

*Figure 5.7: Listing-price error by issue size*

### 5.1.8 Rules-based strategy labels on history

The listing-gain rules (Phase 7) were back-tested by rebuilding each historical IPO's assessment from its out-of-sample forecast.

*Table 5.6: Listing-gain rules on history (after bidding closes, out of sample)*

| Label | IPOs | Mean listing gain | Median | 10th percentile | Listed below issue |
|---|---|---|---|---|---|
| mixed | 205 | +28.5% | +21.2% | 0.0% | 6% |
| favourable | 1 | +2.2% | +2.2% | +2.2% | 0% |
| unfavourable | 149 | +4.9% | +1.2% | −10.2% | 36% |

The **unfavourable** label separates weak listings well:

- **Unfavourable IPOs** had a median listing gain of +1.2%, and 36% of them listed below issue.
- **Mixed IPOs** had a median of +21.2%, and only 6% listed below issue.

The **favourable** label almost never occurs on history (1 IPO). It requires strong category-wise demand, which older aggregator pages do not publish. The label therefore cannot yet be evaluated. This is a data limitation, not evidence about the rule.

### 5.1.9 Case study: Foodlink F&B Holdings

Figure 5.8 follows the forecasts made for *Foodlink F&B Holdings (India) Ltd.* (price band ₹181–191, issue size about ₹361 crore, listed on 3 December 2026).

- **GMP collapse.** The (unofficial) GMP rose to ₹21 on 23 November, then fell to about ₹1 by 29 November.
- **First model.** The forecast stayed between +18% and +24%. That model gave GMP little weight, and a pooled conformal margin made one interval span −33% to +81%.
- **After the blend and group margins.** On 30 November the forecast moved to about +1%.
- **Final day.** On 2 December, a retrain that had added fundamentals to every model made the candidates worse than the GMP baseline, so the GMP-implied gain itself was adopted. (Per-horizon selection of fundamentals later fixed this, Section 3.4.6.) The **last forecast before listing was +0.52% (₹191.99), with an 80% interval of −14.2% to +9.4%**.
- **Outcome.** The stock **opened at ₹192 (+0.52%)**, inside the interval and within one paisa of the forecast.
- **The miss.** The same final forecast gave **P(listing below issue) = 96%**, a confident miss. This motivated the Platt scaling test in Section 5.1.5, which did not improve the probabilities out of sample. Improving the loss probability for IPOs with GMP close to zero therefore remains future work.

![[fig5_8_foodlink_case.png]]

*Figure 5.8: Case study, Foodlink F&B Holdings: GMP history and listing-price forecast at each run*

### 5.1.10 Operational results

The system has run unattended on the production server with these schedules:

- the daily pipeline (12 steps);
- GMP three times a day and subscription snapshots;
- the price download, outcome tracking and alerts each night;
- announcements every 3 hours;
- a weekly retrain, backtest and performance report;
- a monthly performance report.

Six reports and 283 notification attempts have been logged. Live forecasting began on 28 November 2026, and the first forecast IPO (Foodlink) listed on 3 December. The nightly tracking job records each outcome, and the weekly and monthly performance reports publish the live record as it grows (Figure 5.9). Until about ten outcomes exist, these reports mark the live record as *too few to judge*. A training run (9 candidates × 7 horizons, walk-forward) takes about 18 minutes on the 2008 server, and a full backtest about 16 minutes.

![[monthly_performance_report.png]]

*Figure 5.9: Monthly model-performance report produced by the system*

## 5.2 COMPARISON WITH EXISTING SOLUTIONS

### 5.2.1 Feature comparison

Existing solutions fall into four groups:

- IPO aggregator websites (GMP and subscription trackers);
- broker and investment apps (application platforms);
- broker research notes ("subscribe/avoid");
- academic prediction models.

Table 5.7 compares their capabilities with IPO Radar's. The comparison is qualitative and based on the publicly visible features of each category.

*Table 5.7: Feature comparison with existing solutions*

| Capability | Aggregator websites | Broker / investment apps | Broker research notes | Academic models | **IPO Radar** |
|---|---|---|---|---|---|
| Issue details, dates, subscription | Yes | Yes | Yes | No | Yes (multi-source, reconciled) |
| GMP (unofficial) | Yes | Rarely | Sometimes | No | Yes, labelled unofficial |
| Verified financials from the RHP | Summary only | Summary only | Manual | Database data | Yes, extracted and checked (94.3% pass) |
| Peer valuation | Partial | No | Manual | No | Yes, sector-aware |
| Forecast of listing gain | No (GMP only) | No | Qualitative | Yes (point) | Yes, with an 80% interval |
| Post-listing horizons (5 d to 12 m) | No | No | Rarely | Rarely | Yes, 6 horizons, bias labelled |
| Probability of loss | No | No | No | Rarely | Yes, calibrated against outcomes |
| Out-of-sample, walk-forward evaluation | No | No | No | Rarely | Yes, reproducible runs |
| Tracks its own accuracy | No | No | No | No | Yes, weekly and monthly reports |
| Source traceability | No | No | Partial | No | Yes (snapshots, SHA-256) |
| Automated daily report and alerts | Partial | Notifications | No | No | Yes (PDF, Telegram, Slack) |
| Exportable model | No | No | No | Sometimes (code) | Yes (JSON + standalone predictor) |

### 5.2.2 Comparison with the market's own estimate

The most relevant "existing solution" for the listing price is the estimate retail investors actually use: the GMP-implied gain.

*Table 5.8: Comparison with the market's own estimate (GMP), listing price, out of sample*

| Segment | n | Adopted model MAE | GMP-implied MAE | Difference |
|---|---|---|---|---|
| All test IPOs | 355 | **12.89** | 14.82 | −13% |
| Listed in 2023 | 51 | **19.39** | 25.65 | −24% |
| Listed in 2024 | 91 | **21.69** | 26.29 | −17% |
| Listed in 2025 | 103 | 7.61 | **6.99** | +9% |
| Listed in 2026 | 110 | **7.54** | 7.65 | −1% |
| Small issues (< ₹250 Cr) | 64 | 17.12 | **15.38** | +11% |
| Mid issues (₹250–1,000 Cr) | 176 | **12.73** | 15.07 | −16% |
| Large issues (₹1,000–5,000 Cr) | 94 | **11.22** | 13.86 | −19% |
| Very large issues (> ₹5,000 Cr) | 21 | **8.80** | 15.37 | −43% |

Compared with GMP alone, IPO Radar adds three things:

1. a forecast for IPOs without a GMP quote;
2. a calibrated interval and an estimated loss probability;
3. forecasts for the horizons after listing.

Where GMP is complete (2025–26), its point estimate is as good as the model's. The system therefore reports the GMP-implied gain next to its own forecast, and labels forecasts that equal it.

### 5.2.3 Comparison with published approaches

Published IPO prediction studies [13], [14], [15] report results on their own markets and samples, using different targets and validation schemes. Their accuracy figures cannot be compared directly with those reported here. Methodologically, IPO Radar differs from them in four ways:

1. It uses **time-ordered, observable-outcome walk-forward evaluation** instead of random splits.
2. It **benchmarks against the market's own estimate** (GMP) as well as the mean.
3. It reports **calibrated uncertainty** (interval coverage and Brier score), measured on unseen IPOs.
4. It is **deployed**: it forecasts new IPOs daily, records their outcomes, and re-evaluates itself weekly.

<div style="page-break-after: always;"></div>
