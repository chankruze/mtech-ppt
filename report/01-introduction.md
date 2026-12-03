<p style="text-align:center; font-size:16pt;"><b>CHAPTER 1: INTRODUCTION</b></p>

## 1.1 INTRODUCTION

An initial public offering (IPO) is the first sale of a company's shares to the public. In India, mainboard IPOs are offered through a book-building process regulated by the Securities and Exchange Board of India (SEBI) under the ICDR Regulations, 2018 [28]. Bids are collected over three working days, shares are allotted, and the stock lists on the National Stock Exchange (NSE) and BSE a few days later. Applying has become very popular with retail investors over the last six years, and many large issues are now subscribed tens or hundreds of times over.

A recurring finding of IPO research worldwide is that new issues are, on average, **underpriced**: the first-day price is higher than the offer price [2], [3], [5]. Over longer horizons, however, many IPOs underperform the market [1], [4]. Indian studies report large average listing gains with wide variation between issues [8], [9], [10]. In the dataset assembled for this project (501 mainboard IPOs from October 2019 to November 2026), the median listing-day close was **12% above the issue price, yet 27% of issues closed below it** (Figure 3.9). So the "average" gain hides a real chance of loss, and an investor needs an estimate of the *spread* of outcomes as well as the expected value.

Before applying, an investor today must assemble information from several places:

- **The offer document.** The Draft and final Red Herring Prospectus (DRHP/RHP) is filed with SEBI. It is a PDF of typically 300–600 pages containing restated financial statements, the objects of the issue, peer comparisons and risk factors.
- **Exchange data.** BSE and NSE publish issue details and bid-wise subscription, but only during the issue window and in formats intended for people, not programs.
- **Unofficial sentiment.** The *grey market premium* (GMP) is the premium at which IPO shares are informally traded before listing. It is quoted by aggregator websites. It is unregulated and speculative, but widely followed, and research on pre-IPO markets in Europe finds that such prices carry real information about the first-day return [6], [7].
- **Post-listing prices**, needed to judge what actually happened, are spread across daily exchange bhavcopy files.

None of the commonly used public tools combine these sources into a single, verifiable record. None of them state how uncertain their outlook is, or check their past predictions against outcomes.

Machine learning has been applied to IPO return prediction with neural networks, evolutionary rules and random forests [13], [14], [15]. These studies are mostly one-time experiments on a fixed dataset: they are evaluated with random cross-validation (which can leak future information into training), they report point predictions without calibrated intervals, and they are not deployed. In finance, evaluation that ignores time order is known to overstate accuracy [23], [24].

This project, **IPO Radar**, treats IPO research as a data engineering problem as well as a modelling problem. It builds a pipeline that:

1. collects data politely and lawfully from four public sources and keeps immutable raw snapshots;
2. reconciles conflicting values from different sources with an explicit source hierarchy;
3. extracts financial statements from RHP PDFs and verifies them with accounting identities;
4. builds a **point-in-time** dataset, in which every feature uses only information available before the listing day;
5. trains interpretable models, and adopts them only if they beat simple baselines in **walk-forward** evaluation;
6. produces daily **probabilistic** forecasts (expected return, an 80% interval, and the probability of listing below the issue price) for seven horizons;
7. tracks actual outcomes, scores its own past forecasts, and retrains weekly;
8. delivers the results as a daily PDF report, per-IPO messages on Telegram and Slack, and a web dashboard.

The system is a research and decision-support tool. It does **not** give investment advice, and every output says so.

## 1.2 PROBLEM STATEMENT

The problem addressed in this work is to **design, build and evaluate an automated system that produces honest, verifiable, probabilistic forecasts of the listing-day and post-listing returns of Indian mainboard IPOs, from public data only**. It splits into the following sub-problems:

- **Data acquisition without an API.** No source offers an official, documented IPO API. The data must be collected from exchange endpoints, regulator web pages and an aggregator's internal API, within each source's access rules and without bypassing protections.
- **Conflicting and changing data.** The same IPO appears in several sources with different names, values and timestamps, and values change during the issue. The system must resolve entities and keep a full history.
- **Unstructured financial data.** The most important fundamentals exist only inside long PDFs with varying table layouts, scales (₹ lakh, ₹ million, ₹ crore) and bases (consolidated, standalone, restated). They must be extracted and checked.
- **Look-ahead bias.** Features and training targets must not use information that was not available at prediction time. This includes long-horizon outcomes that had not yet happened when an earlier model would have been trained.
- **Uncertainty.** A point forecast is not enough. The intervals and probabilities must be **calibrated**: an 80% interval should contain about 80% of outcomes on new data.
- **Model adoption.** A complex model should be used only if it beats simple alternatives (the historical average, the market's own GMP-implied estimate) on data it has not seen.
- **Operations.** The pipeline must run unattended on modest hardware, with retries, monitoring and alerts, and must not send misleading or repetitive notifications.

## 1.3 OBJECTIVES

### 1.3.1 RELIABLE, AUDITABLE DATA PIPELINE

- Build collectors for BSE, SEBI, NSE archives and InvestorGain. They obey rate limits and stop on any access denial (HTTP 401/403/429 or CAPTCHA).
- Store every raw response in a content-addressed snapshot store before parsing, so every value can be traced to its source.
- Resolve the same IPO across sources (by ISIN, exchange codes, then normalized name and compatible dates). Record discrepancies instead of silently overwriting them.

### 1.3.2 FINANCIAL DOCUMENT INTELLIGENCE

- Download and index offer documents. Extract restated financial statements and check them with accounting identities, for example *revenue + other income = total income*.
- Compute financial ratios (growth, margins, ROE, ROCE, leverage, cash conversion) and sector-aware valuation against listed peers named in the RHP.
- Use a large language model only for qualitative reading (business profile, litigation, auditor remarks). Every finding must carry a verbatim quote from the cited page, and the quote is checked automatically.

### 1.3.3 CALIBRATED FORECASTING

- Build a point-in-time dataset of every mainboard IPO since October 2019, with corporate-action-adjusted outcomes at seven horizons: listing open and close, 5 sessions, 30, 90, 180 and 365 days.
- Compare interpretable candidates (ridge, conformalized quantile regression, a learned GMP blend, with and without fundamentals) against three baselines using walk-forward validation.
- Report expected return, an 80% interval and P(listing below issue). Test whether the intervals and probabilities are calibrated, and correct them only where an out-of-sample test supports the correction.

### 1.3.4 HONEST EVALUATION AND MONITORING

- Make each backtest reproducible (code version, dataset hash, configuration and every prediction stored).
- Track real outcomes after listing, score live forecasts against them, and publish weekly and monthly performance reports.
- Label horizons that are systematically biased, and keep them out of the decision rules.

### 1.3.5 DELIVERY

- Run the whole pipeline daily on a local server.
- Deliver a PDF report with charts and per-IPO messages, serve an authenticated dashboard, and export each trained model as a standalone artifact.

## 1.4 SIGNIFICANCE AND MOTIVATION OF THE PROJECT WORK

Retail participation in Indian IPOs is large, and decisions are often based on a single number: the GMP quoted on a website, or a "subscribe/avoid" label from a broker. Both are useful but incomplete:

- GMP is unofficial, can change sharply in the last few days, and exists only for some issues and only shortly before listing.
- Analyst labels rarely state their assumptions, and are never checked against outcomes.

The motivation for this project is to give an investor or analyst **the same evidence in one place, with its uncertainty stated and its track record measured**.

From a data science point of view, the problem is a good test of practices that are often skipped in academic work:

- **Point-in-time correctness.** The project found and fixed a look-ahead error in its own first version: long-horizon outcomes were being used to train models for earlier test blocks. Fixing it changed the 12-month sample from 233 to 143 test IPOs and lowered the interval coverage from 75% to 70%. This shows how easily such errors inflate published results.
- **Baselines.** The GMP-implied gain is a strong baseline for the listing price. A model that cannot beat it adds no value, however sophisticated it is.
- **Calibration.** A forecast interval is useful only if it holds the stated share of outcomes. Conformal prediction gives such guarantees under exchangeability [18], [19], [25], but markets drift. The system therefore measures coverage out of sample and corrects only where that measurement supports a correction.
- **Engineering for real constraints.** The production server is an Intel Xeon X5470 from 2008, which cannot run modern NumPy builds. All models are therefore written in pure Python, which keeps them interpretable and easy to export.

A case from the live system shows why this matters:

- **Before the fix.** For *Foodlink F&B Holdings*, the GMP fell from ₹21 to about ₹1 in the week before listing. The first model still forecast a listing gain of about +18%, because it gave GMP little weight: most of its training IPOs pre-date GMP data.
- **The fix.** A new *blend* model learns that weight from held-out data. With it, the forecast moved to about +1%. The last forecast before listing was +0.5% (₹191.99).
- **The outcome.** The stock opened at ₹192 on 3 December 2026.
- **What still needs work.** The same case exposed a separate weakness, an over-confident probability of listing below issue. That weakness was then tested out of sample (Section 5.1.5).

## 1.5 ORGANIZATION OF PROJECT REPORT

### 1.5.1 INTRODUCTION (Chapter 1)

(a) Introduction &nbsp; (b) Problem statement &nbsp; (c) Objectives &nbsp; (d) Significance and motivation

### 1.5.2 LITERATURE SURVEY (Chapter 2)

(a) IPO underpricing and long-run performance &nbsp; (b) Indian IPO studies &nbsp; (c) Grey markets and investor sentiment &nbsp; (d) Machine learning for IPO prediction &nbsp; (e) Uncertainty quantification and calibration &nbsp; (f) Evaluation of financial models &nbsp; (g) Language models for document analysis &nbsp; (h) Key gaps

### 1.5.3 SYSTEM DEVELOPMENT (Chapter 3)

(a) Requirements &nbsp; (b) Architecture, data flow, ER and deployment design &nbsp; (c) Data preparation &nbsp; (d) Implementation of the prediction, strategy, reporting and dashboard modules &nbsp; (e) Key challenges

### 1.5.4 TESTING (Chapter 4)

(a) Testing strategy &nbsp; (b) Test cases and outcomes

### 1.5.5 RESULTS AND EVALUATION (Chapter 5)

(a) Walk-forward backtest results &nbsp; (b) Calibration &nbsp; (c) Segment analysis &nbsp; (d) Case study &nbsp; (e) Comparison with existing solutions

### 1.5.6 CONCLUSION AND FUTURE WORK (Chapter 6)

(a) Conclusion &nbsp; (b) Future scope for the dissertation phase

<div style="page-break-after: always;"></div>
