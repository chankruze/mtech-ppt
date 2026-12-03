<div style="text-align:center; font-family: 'Times New Roman', serif;">

<br>

<p style="font-size:18pt;"><b>A PRE-DISSERTATION ON</b></p>

<br>

<p style="font-size:20pt;"><b>IPO RADAR: A DATA PIPELINE AND CALIBRATED FORECASTING SYSTEM FOR INDIAN MAINBOARD IPOs</b></p>

<br>

<p style="font-size:13pt;">This is submitted in partial fulfilment of the requirement for the degree of</p>

<br>

<p style="font-size:15pt;"><b>MASTER OF TECHNOLOGY IN<br>COMPUTER SCIENCE AND ENGINEERING (ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING)</b></p>

<p style="font-size:13pt;">By</p>

<br>

<p style="font-size:15pt;"><b>Chandan Kumar Mandal</b><br>Regd. No.: 2507289004</p>

<br><br><br>

<p style="font-size:13pt;">UNDER THE GUIDANCE OF:</p>

<p style="font-size:14pt;"><b>Mr. Sibananda Behera</b></p>

<p style="font-size:13pt;">Course Coordinator, Department of Computer Science and Engineering</p>

<br>

<p style="font-size:15pt;"><b>TRIDENT ACADEMY OF TECHNOLOGY<br>BHUBANESWAR<br>2026</b></p>

</div>

<div style="page-break-after: always;"></div>

<div style="text-align:center;">

<p style="font-size:14pt;"><b>MASTER IN TECHNOLOGY<br>TRIDENT ACADEMY OF TECHNOLOGY</b></p>

<p style="font-size:16pt;"><b>CERTIFICATE OF APPROVAL</b></p>

</div>

This MTech Pre-dissertation work submitted by the candidate **Chandan Kumar Mandal** bearing BPUT Roll No.: **2507289004** is accepted in partial fulfilment of the requirement for the award of the degree of Master of Technology in Computer Science and Engineering (Artificial Intelligence and Machine Learning) of Biju Patnaik University of Technology, Odisha.

<br><br><br><br><br><br><br>

| | |
|:---|---:|
| **Mr. Sibananda Behera** | **Prof. (Dr.) Abhaya Kumar Samal** |
| Course Coordinator, Dept. of CSE | Dean, School of Computing |
| Trident Academy of Technology, Bhubaneswar | Trident Academy of Technology, Bhubaneswar |

<p style="text-align:center;">i</p>

<div style="page-break-after: always;"></div>

<p style="text-align:center; font-size:16pt;"><b>DECLARATION</b></p>

I, **Chandan Kumar Mandal**, declare that the dissertation work presented through this report was carried out by me in accordance with the requirements and in compliance with the Academic Regulations of the Biju Patnaik University of Technology (BPUT) for the Master of Technology (MTech) Degree Programme in Computer Science & Engineering (Artificial Intelligence and Machine Learning), and that it has not been submitted for any other academic award. Except where indicated by specific reference in the text, the work is solely my own work.

Work done in collaboration with, or with the assistance of, others has been acknowledged and is indicated as such. Any views expressed in the report are those of the author.

<br><br><br><br><br><br>

Place: Bhubaneswar &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Signature of the Candidate

Date:

<p style="text-align:right;">Name: Chandan Kumar Mandal<br>Regd. No.: 2507289004</p>

<p style="text-align:center;">ii</p>

<div style="page-break-after: always;"></div>

<p style="text-align:center; font-size:16pt;"><b>CERTIFICATE</b></p>

This is to certify that the report of the Pre-Dissertation work on the topic entitled **"IPO RADAR: A DATA PIPELINE AND CALIBRATED FORECASTING SYSTEM FOR INDIAN MAINBOARD IPOs"**, which is submitted by **Chandan Kumar Mandal** in partial fulfilment of the requirement for the award of the degree of Master of Technology in Computer Science and Engineering (Artificial Intelligence and Machine Learning) of Biju Patnaik University of Technology, Odisha, is a bonafide record of the candidate's own work carried out under my supervision.

<br><br><br><br><br><br><br>

| | |
|:---|---:|
| **Mr. Sibananda Behera** | **Prof. (Dr.) Abhaya Kumar Samal** |
| Course Coordinator, Dept. of CSE | Dean, School of Computing |
| Trident Academy of Technology, Bhubaneswar | Trident Academy of Technology, Bhubaneswar |

<p style="text-align:center;">iii</p>

<div style="page-break-after: always;"></div>

<p style="text-align:center; font-size:16pt;"><b>ACKNOWLEDGEMENT</b></p>

I take this opportunity to express my gratitude to the people who have been instrumental in the successful completion of this project. I am, in the first place, obliged and grateful to my family members and teachers, without whose support and care I could not have completed this dissertation work. I express my deep gratitude towards my guide, **Mr. Sibananda Behera**, Course Coordinator, Dept. of CSE, Trident Academy of Technology, Bhubaneswar, for the support, encouragement and help throughout this work.

I convey my sincere thanks to the HOD, Department of CSE, the Dean, School of Computing, and the Principal of Trident Academy of Technology, Bhubaneswar, for their permission and cooperation in the completion of the project. I would like to extend my gratitude to the Department of Computer Science & Engineering, Trident Academy of Technology, Bhubaneswar, for its support and cooperation.

Finally, I extend my appreciation to all my friends, teaching and non-teaching staff, who directly or indirectly helped me in this endeavour.

<br><br><br>

<p style="text-align:right;">With sincere regards,<br>Chandan Kumar Mandal<br>Regd. No.: 2507289004<br>MTech 3rd Semester</p>

<p style="text-align:center;">iv</p>

<div style="page-break-after: always;"></div>

<p style="text-align:center; font-size:16pt;"><b>ABSTRACT</b></p>

Initial public offerings (IPOs) on Indian exchanges attract millions of retail applications. The information an applicant needs is scattered across several places: exchange websites, regulator filings that run to hundreds of pages, and an unofficial "grey market premium" (GMP) quoted by aggregators. Most public tools report this information without any statement of how uncertain it is, and published forecasting studies are usually one-off, in-sample analyses that are never deployed or tested on new issues.

This project builds **IPO Radar**, an end-to-end, locally hosted research platform for Indian mainboard IPOs. The platform:

- collects data from four public sources (BSE, SEBI, NSE archives and InvestorGain), keeping immutable raw snapshots and reconciling conflicting values;
- extracts and verifies financial statements from offer documents;
- computes sector-aware valuation and sentiment indicators;
- produces daily, probabilistic forecasts of listing-day and post-listing returns.

The dataset covers **501 mainboard IPOs listed between October 2019 and November 2026**, with 3.7 million NSE price bars used to compute corporate-action-adjusted outcomes at seven horizons, from the listing price to 12 months.

The prediction engine is written in pure Python so that it runs on the deployment server's 2008-era CPU. It compares interpretable models against three baselines (historical mean, GMP-implied gain, valuation-only):

- ridge regression;
- conformalized quantile regression with group-wise margins;
- a "blend" model that learns, on held-out data, how far to move toward the GMP-implied gain;
- a logistic classifier for the probability of listing below the issue price.

Every figure is produced by expanding-window walk-forward validation that uses only outcomes observable before each test block. A model is adopted only if it beats every baseline out of sample, and an interval is widened only if its measured coverage is too low.

On 355 out-of-sample IPOs, the adopted model forecasts the listing price with a mean absolute error (MAE) of **12.89 percentage points, against 14.82 for the GMP-implied baseline** (13% lower), with 86% directional accuracy and 88% coverage of its 80% interval. The probability of listing below issue scores a **Brier score of 0.124 against 0.157** for the base rate. Two calibration measures were tested out of sample. Widening the 3- and 6-month intervals raised their coverage from 72% to 82% and 79%, so it was adopted. Platt scaling did not improve the Brier score, so it was rejected. The evaluation also states its limits. The advantage over GMP disappears for 2025–26 listings, where GMP data is complete. Forecasts beyond three months are systematically optimistic and are therefore labelled *biased* and excluded from the strategy rules.

The system runs unattended in Docker on a local server. It delivers daily PDF reports and per-IPO messages to Telegram and Slack, serves an authenticated web dashboard over HTTPS, and exports each trained model as a standalone artifact that other teams can run without the database.

**Keywords:** IPO listing gains, grey market premium, conformal prediction, quantile regression, probability calibration, walk-forward validation, financial document extraction, data pipeline.

<br>

Place: Bhubaneswar &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Chandan Kumar Mandal

Date: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Regd. No.: 2507289004

<p style="text-align:center;">v</p>

<div style="page-break-after: always;"></div>

<p style="text-align:center; font-size:16pt;"><b>TABLE OF CONTENTS</b></p>

| CONTENTS | PAGE NO. |
|:---|---:|
| CERTIFICATE OF APPROVAL | (i) |
| CANDIDATE'S DECLARATION | (ii) |
| CERTIFICATE | (iii) |
| ACKNOWLEDGEMENT | (iv) |
| ABSTRACT | (v) |
| LIST OF FIGURES | (vii) |
| LIST OF TABLES | (viii) |
| **1. INTRODUCTION** | |
| 1.1 Introduction | |
| 1.2 Problem Statement | |
| 1.3 Objectives | |
| 1.4 Significance and Motivation of the Project Work | |
| 1.5 Organization of Project Report | |
| **2. LITERATURE SURVEY** | |
| 2.1 Overview of Relevant Literature | |
| 2.2 Key Gaps in the Literature | |
| **3. SYSTEM DEVELOPMENT** | |
| 3.1 Requirements and Analysis | |
| 3.2 Project Design and Architecture | |
| 3.3 Data Preparation | |
| 3.4 Implementation | |
| 3.5 Key Challenges | |
| **4. TESTING** | |
| 4.1 Testing Strategy | |
| 4.2 Test Cases and Outcomes | |
| **5. RESULTS AND EVALUATION** | |
| 5.1 Results | |
| 5.2 Comparison with Existing Solutions | |
| **6. CONCLUSIONS AND FUTURE SCOPE** | |
| 6.1 Conclusion | |
| 6.2 Future Scope | |
| REFERENCES | |
| APPENDIX | |
| PLAGIARISM CERTIFICATE | |

*(Fill in page numbers after the final PDF export.)*

<div style="page-break-after: always;"></div>

<p style="text-align:center; font-size:16pt;"><b>LIST OF FIGURES</b></p>

| FIGURE NUMBER | LABEL |
|:---|:---|
| 3.1 | System architecture of IPO Radar |
| 3.2 | Context diagram (Level 0 data flow diagram) |
| 3.3 | Level 1 data flow diagram |
| 3.4 | Entity relationship diagram (core entities) |
| 3.5 | Deployment diagram |
| 3.6 | Methodology flow |
| 3.7 | Expanding-window walk-forward validation |
| 3.8 | Mainboard IPOs in the dataset, by listing year |
| 3.9 | Distribution of listing-day returns |
| 3.10 | Feature availability across the 501 IPOs |
| 4.1 | Sample daily report: overview page (PDF) |
| 4.2 | Sample daily report: per-IPO charts and evidence (PDF) |
| 5.1 | Out-of-sample error: adopted model vs best baseline, per horizon |
| 5.2 | Listing-price forecast: every candidate model, out of sample |
| 5.3 | 80% interval coverage before and after widening |
| 5.4 | Predicted vs actual listing gain: GMP baseline and adopted model |
| 5.5 | Reliability diagram of P(listing below issue) |
| 5.6 | Listing-price error by listing year |
| 5.7 | Listing-price error by issue size |
| 5.8 | Case study: Foodlink F&B Holdings, GMP and forecast history |
| 5.9 | Monthly model-performance report (PDF) |

<p style="text-align:center; font-size:16pt;"><b>LIST OF TABLES</b></p>

| TABLE NUMBER | LABEL |
|:---|:---|
| 2.1 | Summary of reviewed literature |
| 3.1 | Hardware requirements |
| 3.2 | Software stack |
| 3.3 | Data sources and their roles |
| 3.4 | Model features |
| 3.5 | Candidate models |
| 3.6 | Key architecture decisions |
| 4.1 | Test suite composition |
| 4.2 | Test cases and outcomes |
| 5.1 | Data collected by the platform |
| 5.2 | Walk-forward backtest summary per horizon |
| 5.3 | Listing-price candidates, out of sample |
| 5.4 | Interval widening for undercovering horizons |
| 5.5 | Probability calibration: logistic vs Platt scaling |
| 5.6 | Listing-gain rules on history |
| 5.7 | Feature comparison with existing solutions |
| 5.8 | Comparison with the market's own estimate (GMP) |

<div style="page-break-after: always;"></div>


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


<p style="text-align:center; font-size:16pt;"><b>CHAPTER 2: LITERATURE SURVEY</b></p>

## 2.1 OVERVIEW OF RELEVANT LITERATURE

The literature relevant to this work falls into seven areas:

- the finance literature on IPO pricing and performance;
- studies of the Indian IPO market;
- the information in pre-IPO (grey) markets;
- machine learning studies that predict IPO returns;
- methods for uncertainty quantification and probability calibration;
- the correct evaluation of predictive models on financial time series;
- the reliability of large language models for document analysis.

### 2.1.1 IPO underpricing and long-run performance

**Ibbotson [3]** documented that new issues in the United States are, on average, priced below their first-day market value. This finding is now called *underpricing* and has been confirmed in nearly every market studied. Several explanations have been proposed:

- **Rock [2]: the winner's curse.** Uninformed investors receive larger allocations of the issues that informed investors avoid. Issues must therefore be underpriced on average to keep uninformed investors participating.
- **Ljungqvist [5]** surveys the competing explanations: information asymmetry, the bargaining power of underwriters, signalling, and behavioural explanations based on investor sentiment.
- **Ritter and Welch [30]** review IPO activity, pricing and allocation. They conclude that sentiment and agency problems explain much of the time variation in underpricing.

Beyond the first day, **Ritter [1]** found that IPOs underperformed comparable firms over three years. **Loughran and Ritter [4]** called this the "new issues puzzle".

These results matter for the design of IPO Radar in two ways:

1. The return distribution has a positive mean but a long left tail. A single expected value is therefore not enough, and the system reports intervals and a loss probability.
2. Short- and long-horizon outcomes behave very differently, so they need separate models and separate evaluation.

### 2.1.2 Studies of the Indian IPO market

- **Krishnamurti and Kumar [8]** studied the initial listing performance of Indian IPOs. They reported large average initial returns, which they related to the long delay between offer and listing in that period, and to the issue's characteristics.
- **Ghosh [9]** examined underpricing in Indian IPOs. Underpricing was related to factors such as issue size, the delay to listing and market conditions, and it fell after book-building was introduced.
- **Sahoo and Rajib [10]** studied after-market performance for 2002–2006 IPOs. Initial gains were followed by weaker returns over longer horizons, consistent with the international evidence.
- **Deb and Marisetty [11]** studied the mandatory IPO grading introduced by SEBI. Grading carried some information for the pricing and demand of issues.
- **Neupane and Poshakwale [12]** used India's transparent book-building process, which publishes subscription by investor category during the bid period. Information about institutional demand affected retail participation and initial returns.

This supports using **category-wise subscription** (QIB, NII, retail) as a feature. It is collected in this project, though older aggregator pages publish only the total (Section 3.3).

These studies use classical regression on historical samples. They establish which variables matter, but they do not produce forecasts for new issues or measure out-of-sample accuracy.

### 2.1.3 Grey markets and pre-IPO prices

- **Löffler, Panther and Theissen [6]** studied the German pre-IPO ("when-issued") market. Pre-IPO prices were good, though not unbiased, predictors of the first-day price, and carried more information than the bookbuilding range.
- **Cornelli, Goldreich and Ljungqvist [7]** used European grey markets to measure investor sentiment. High grey-market prices predicted high first-day prices but long-run underperformance, consistent with over-optimistic small investors.

In India, the GMP quoted by aggregators plays the same role. It is informal and unregulated, so this project treats it as **unofficial and speculative**. It is shown with that label everywhere and is never trusted alone. It is also used as the strongest **baseline**: any model for the listing price must beat the GMP-implied gain to be adopted.

### 2.1.4 Machine learning for IPO return prediction

- **Reber, Berry and Toms [13]** used neural networks to predict the mispricing of IPOs and compared them with regression.
- **Quintana, Luque and Isasi [14]** used an evolutionary rule-based system to predict underpricing, with interpretable rules.
- **Baba and Sevil [15]** applied random forests to predict IPO initial returns on Borsa Istanbul, and reported the variables with the most predictive importance.

Across these studies, three common limitations appear:

1. They are evaluated on a fixed historical sample, often with random splits.
2. They report point forecasts, and rarely evaluate whether their uncertainty estimates are calibrated.
3. They do not compare against the market's own pre-listing estimate (the grey-market price), which is the natural benchmark.

None of the reviewed studies describes a deployed system that is re-evaluated as new IPOs list.

### 2.1.5 Regression, quantile regression and conformal prediction

- **Ridge regression [16]** shrinks linear coefficients to reduce variance when features are correlated, which is the case for subscription categories and market indicators.
- **Quantile regression [17]** estimates conditional quantiles instead of the mean. Fitting the 10th, 50th and 90th percentiles gives an interval whose width can vary from one IPO to another.

Quantile regression intervals are not guaranteed to hold their nominal coverage on new data. **Conformal prediction [18], [25]** gives a distribution-free guarantee: if the data are exchangeable, intervals built from the quantiles of held-out "conformity scores" contain the true value with at least the stated probability. **Conformalized quantile regression (CQR), proposed by Romano, Patterson and Candès [19]**, combines the two:

1. Quantile lines are fitted on one part of the data.
2. Their errors are scored on a held-out part.
3. Each interval is widened by the required quantile of those errors.

The result is adaptive (wider for harder cases) and has guaranteed coverage under exchangeability. Financial data are not exchangeable over time, so the guarantee is only approximate. This is why IPO Radar measures coverage in walk-forward evaluation and corrects it when it falls short (Section 3.4.6).

### 2.1.6 Probability calibration and scoring

A probability forecast is *calibrated* if, among all cases given probability *p*, the event happens about *p* of the time.

- **The Brier score [21]** (the mean squared error of probability forecasts) and log loss are **strictly proper scoring rules [22]**: they reward honest probabilities.
- **Platt [20]** proposed fitting a logistic function to a classifier's scores on held-out data to obtain calibrated probabilities.
- **Niculescu-Mizil and Caruana [26]** compared Platt scaling with isotonic regression across learning algorithms. Models that are already probabilistic, such as logistic regression, often need little correction, and calibration can hurt when the calibration set is small.

This project tests Platt scaling against the raw logistic model out of sample and adopts it only if it lowers the Brier score. The result was negative (Section 5.1.5).

### 2.1.7 Evaluation of predictive models on financial time series

- **Bergmeir and Benítez [23]** showed that standard k-fold cross-validation can be misleading for time-dependent data, and recommended out-of-sample evaluation that respects time order.
- **López de Prado [24]** described how information leakage and backtest overfitting produce false discoveries in financial machine learning. He recommended purging training samples whose labels overlap the test period.

IPO Radar applies this idea directly. A 12-month return is not known until 12 months after listing. When the model for a test block is trained, only samples **whose outcome was observable before the block's first listing date** are used.

### 2.1.8 Large language models for document analysis

Large language models (LLMs) can read long documents and summarise them. However, they are prone to **hallucination**: fluent statements that are not supported by the source [27].

- **Retrieval-augmented generation [29]** reduces hallucination by grounding the model in retrieved passages.

IPO Radar goes further, with three rules:

1. The LLM receives only selected, page-numbered RHP pages.
2. It must return structured JSON in which every finding has a verbatim quote.
3. A deterministic checker confirms that each quote appears on the cited page and that every number in the finding appears in the quote. Unverified findings are kept but excluded from reports.

The LLM is never used for numbers that the deterministic extractor can produce.

### 2.1.9 Summary of reviewed literature

*Table 2.1: Summary of reviewed literature*

| Ref. | Authors (year) | Focus | Method | Relevance / limitation for this work |
|---|---|---|---|---|
| [3] | Ibbotson (1975) | US IPO first-day returns | Event study | Establishes underpricing; no forecasting |
| [2] | Rock (1986) | Why IPOs are underpriced | Theory (winner's curse) | Explains positive mean, motivates loss probability |
| [1] | Ritter (1991) | Long-run IPO performance | Matched-firm returns | Long horizons differ from listing; separate models needed |
| [4] | Loughran & Ritter (1995) | New issues puzzle | Long-run returns | Long-horizon underperformance; our 6–12 m forecasts show optimism bias |
| [5] | Ljungqvist (2007) | Survey of underpricing | Review | Theoretical background for features |
| [6] | Löffler et al. (2005) | Pre-IPO market prices (Germany) | Empirical | Grey-market prices are informative: GMP as baseline |
| [7] | Cornelli et al. (2006) | Grey markets and sentiment (Europe) | Empirical | GMP reflects sentiment; not to be trusted alone |
| [8] | Krishnamurti & Kumar (2002) | Indian listing performance | Regression | Indian evidence; in-sample only |
| [9] | Ghosh (2005) | Indian underpricing | Regression | Determinants; no out-of-sample test |
| [10] | Sahoo & Rajib (2010) | Indian after-market performance | Event study | Short vs long horizon contrast |
| [12] | Neupane & Poshakwale (2012) | Book-building transparency, India | Empirical | Supports category subscription features |
| [13] | Reber et al. (2005) | Predicting IPO mispricing | Neural networks | ML on IPOs; point forecasts, not deployed |
| [14] | Quintana et al. (2005) | Underpricing prediction | Evolutionary rules | Interpretable rules; no calibration |
| [15] | Baba & Sevil (2020) | IPO initial returns (Turkey) | Random forest | Recent ML study; no GMP benchmark or intervals |
| [19] | Romano et al. (2019) | Conformalized quantile regression | Conformal prediction | Core interval method used here |
| [20] | Platt (1999) | Probability calibration | Logistic scaling | Tested here; not adopted (no OOS gain) |
| [23] | Bergmeir & Benítez (2012) | Time-series model evaluation | Empirical | Motivates walk-forward validation |
| [24] | López de Prado (2018) | Leakage in financial ML | Methodology | Motivates observable-outcome training |
| [27] | Ji et al. (2023) | LLM hallucination | Survey | Motivates citation verification of LLM findings |

## 2.2 KEY GAPS IN THE LITERATURE

The review shows the following gaps, which this project addresses:

- **No deployed, continuously evaluated system.** Academic studies of Indian IPOs are historical analyses. Public websites show data but make no measurable forecasts. No reviewed work keeps forecasting new issues and publishes its own live accuracy.
- **Point forecasts without calibrated uncertainty.** Studies report predicted returns and, at best, in-sample error. The coverage of prediction intervals, and the calibration of loss probabilities, on unseen IPOs are rarely measured. For an investor, the chance of listing below the issue price matters as much as the expected gain.
- **The market's own estimate is not used as a benchmark.** The grey-market price is the estimate most Indian retail investors actually use. A model that does not beat it on the same IPOs has no practical value, but ML studies compare only against other ML models or a mean.
- **Look-ahead and evaluation leakage.** Random cross-validation, and training on outcomes that were not yet observable, inflate accuracy. Long-horizon returns are especially affected, because their labels become known months later.
- **Unverified fundamentals.** Studies use financial variables from commercial databases. For new issues, the only source is the RHP, which must be extracted. Extraction errors are rarely measured, and LLM-based extraction can invent numbers.
- **Lack of reproducibility.** Results are seldom tied to an exact dataset version and code version, so they cannot be re-run or audited.
- **Ignoring data availability and drift.** GMP and category subscription are missing for many older IPOs. The market regime also changes, for example the 2020–21 boom and the 2024–25 cycle. Models trained on one regime can be biased in another, and this is seldom reported.
- **Access and legal constraints.** Much IPO data sits behind anti-bot protections or restrictive terms. A practical system must work within them and say what it cannot collect, which the literature does not discuss.

<div style="page-break-after: always;"></div>


<p style="text-align:center; font-size:16pt;"><b>CHAPTER 3: SYSTEM DEVELOPMENT</b></p>

## 3.1 REQUIREMENTS AND ANALYSIS

### 3.1.1 HARDWARE REQUIREMENTS

The system was deliberately designed to run on modest hardware that was already available. It needs no GPU.

*Table 3.1: Hardware requirements*

| Component | Used in this project | Role |
|---|---|---|
| Production server | Intel Xeon X5470 (2008, 4 cores, pre x86-64-v2), Ubuntu, Docker | Runs PostgreSQL, scheduled jobs and the web dashboard 24×7 |
| Development machine | macOS laptop | Development, image builds, BSE collection (BSE blocks the server's IP), LLM jobs |
| Edge server | Existing nginx reverse proxy with Let's Encrypt TLS | Publishes the dashboard at an HTTPS subdomain |
| Storage | Local disk; 6-month retention for offer-document PDFs | ~240 k indexed PDF pages, 3.7 M price rows |
| Network | Ordinary broadband | Polite HTTP collection, Telegram/Slack delivery |

The server's CPU lacks the SSE4.2/POPCNT instructions that modern NumPy wheels require. This constraint shaped two design decisions (ADR-015):

- **Pure-Python models.** All models (ridge regression, iteratively reweighted least squares for quantile regression, logistic regression) are implemented in pure Python.
- **Plain SVG charts.** Charts are drawn as SVG and rasterised with PyMuPDF.

### 3.1.2 SOFTWARE REQUIREMENTS

*Table 3.2: Software stack*

| Layer | Technology |
|---|---|
| Language and packaging | Python 3.14 (≥ 3.12), `uv` with a hash-locked lockfile |
| Database | PostgreSQL 16, SQLAlchemy 2 ORM, Alembic migrations (31) |
| Data acquisition | `httpx` with a custom polite client (rate limit, retries, access-denied hard stop) |
| Validation and settings | Pydantic 2, pydantic-settings (secrets as `SecretStr`) |
| PDF processing | PyMuPDF (text layer, page index, table geometry; SVG→PNG for charts) |
| CLI and scheduling | Typer CLI `ipo-intelligence`; Linux cron with `flock`; macOS launchd for Mac-only jobs |
| Web | FastAPI + Jinja2 templates on uvicorn; HTTP Basic auth (scrypt), CSRF tokens |
| AI analysis | Claude via headless Claude Code (local) or the Anthropic API, strict JSON schema |
| Notifications | Telegram Bot API, Slack incoming webhooks, WhatsApp Cloud API |
| Logging | structlog (JSON in production, secret redaction) |
| Quality | pytest (794 tests), ruff, mypy `--strict`, pre-commit hooks |
| Deployment | Docker / Docker Compose; images streamed over SSH (no registry) |
| Diagrams and charts | Graphviz, matplotlib (report figures only) |

### 3.1.3 FUNCTIONAL REQUIREMENTS

1. **FR1. Discovery:** discover every upcoming, open and recently listed mainboard IPO from BSE, InvestorGain and SEBI, at least daily.
2. **FR2. Reconciliation:** resolve each IPO across sources and keep every observed value with its source and time. Report disagreements beyond field tolerances.
3. **FR3. Documents:** download and index each IPO's DRHP/RHP, and extract summary financial statements, offer structure and peer comparisons.
4. **FR4. Verification:** check extracted figures with accounting identities, and flag DRHP/RHP conflicts.
5. **FR5. Analytics:** compute financial metrics, valuation multiples against peers, GMP analytics and subscription demand.
6. **FR6. Forecasting:** for each unlisted IPO, forecast seven horizons, each with an expected value, an 80% interval, scenario probabilities and P(listing below issue).
7. **FR7. Strategy:** assess five strategies with traced, rules-based reasons, entry and target ranges, risk level, stop conditions and catalysts.
8. **FR8. Reporting:** produce a daily report (text, Telegram HTML, PDF with charts) and send it to the configured channels. Allow a manual "send now".
9. **FR9. Tracking:** record actual outcomes from NSE prices, compare them with the last forecast before listing, and alert on watched IPOs.
10. **FR10. Evaluation:** run reproducible walk-forward backtests weekly, and publish weekly and monthly performance reports.
11. **FR11. Dashboard and sharing:** provide a dashboard and export the adopted models for other teams.

### 3.1.4 NON-FUNCTIONAL REQUIREMENTS

- **Correctness over coverage.** A missing value stays missing, never zero. Placeholders such as "₹[●]" are never parsed as numbers.
- **No look-ahead.** Features use only data dated before the prediction time. Training uses only outcomes observable before each test block.
- **Traceability.** Every value links to a raw snapshot (SHA-256). Every metric records its formula and input fact IDs.
- **Lawful, polite access.** Respect rate limits and terms. Never bypass authentication, CAPTCHAs or anti-bot systems. Stop a source for the run on 401/403/429.
- **Idempotence.** Re-running a job writes no duplicates.
- **Reliability.** Each pipeline step has a timeout and two retries. One failed step doesn't stop the others. A crashed run is marked abandoned, and catch-up runs recover missed days.
- **Security.** Secrets live only in `.env` and are redacted from logs. The dashboard sits behind HTTPS and Basic auth, and write actions need a CSRF token and a same-origin check.
- **Honest output.** Every output carries a not-investment-advice disclaimer. The words "confidence" and "guaranteed" are banned from forecasts (a test enforces this). GMP is always labelled unofficial.

### 3.1.5 ANALYSIS

**Feasibility of data sources.** A reconnaissance phase (Phase 0) made about 150 manual requests across the candidate sources before any code was written:

- **No official, documented IPO API exists.**
- **BSE's** IPO endpoints return JSON for issues, official category-wise subscription and the document register.
- **SEBI's** filing pages embed direct PDF links (2,292 DRHPs, 1,302 RHPs and 1,591 prospectuses listed at the time).
- **InvestorGain's** internal API returns issue details (283 fields), daily and intraday GMP and day-wise subscription.
- **NSE's** website and API are protected by Akamai and were not used. Its **static archives** (bhavcopies, equity master, announcements RSS) are accessible and official.
- **Groww's** website terms prohibit copying into a database, so it was excluded.

This analysis fixed the source hierarchy used throughout the project (Table 3.3).

**Why interpretable models.** The sample is small: about 500 IPOs, with 145–355 test IPOs per horizon. Many features are missing for older issues. In this setting, regularised linear and quantile models are competitive, and their coefficients can be inspected. Random forests and boosting were deferred: they must first beat these models out of sample (ADR-015).

**Why walk-forward evaluation.** IPOs arrive in time order, and the market regime changes. Only a forward-moving evaluation reproduces the real use of the model.

## 3.2 PROJECT DESIGN AND ARCHITECTURE

### 3.2.1 System architecture

The system is a **modular monolith** (ADR-001): one Python package, `ipo_intelligence`, run as CLI jobs by a scheduler and as a web application. It is organised in four layers (Figure 3.1):

- **Collectors** (one per source) return typed results without touching the database.
- **The ingestion service** stores raw snapshots, appends observations, resolves entities and records discrepancies.
- **Analysis engines** read from and write to PostgreSQL.
- **Output services** (reports, notifications, dashboard, model artifacts) only read the stored results. The report therefore never says more than the stored research profile.

![[fig3_1_architecture.png]]

*Figure 3.1: System architecture of IPO Radar*

### 3.2.2 Data flow diagrams

Figure 3.2 shows the system in its environment:

- The exchanges, the regulator and an aggregator supply data.
- An LLM provider reads selected document pages.
- Investors use the dashboard.
- Messaging channels receive reports.
- Other teams receive model artifacts.

![[fig3_2_dfd_level0.png]]

*Figure 3.2: Context diagram (Level 0 data flow diagram)*

Figure 3.3 breaks the system into eight processes and six data stores. Process 4.0 (*build point-in-time dataset*) is central: it is the only path from stored data to the models, and it enforces that only data dated before the listing day is used.

![[fig3_3_dfd_level1.png]]

*Figure 3.3: Level 1 data flow diagram*

### 3.2.3 Database design

The database has **41 tables** created by 31 Alembic migrations. Its design follows four principles:

1. **Multi-source records are never overwritten.** Each source's view of an IPO is a *source record*. Every value it reports is appended to `ipo_issue_observations` with the observation time and a link to the raw snapshot. The IPO's resolved value is derived from the most authoritative source, then the most recent (ADR-002).
2. **Content addressing.** Raw responses and PDFs are identified by SHA-256 (ADR-003, ADR-009). Facts extracted from a PDF are keyed by its hash, so they survive when the PDF is pruned after six months.
3. **Append-only histories.** Subscription snapshots, GMP revisions, predictions and strategy assessments are append-only. This allows later scoring of what was known when.
4. **Write-once outcomes.** `prediction_outcomes` records each IPO's actual return per horizon once, and never changes it.

![[fig3_4_er.png]]

*Figure 3.4: Entity relationship diagram (core entities, simplified)*

### 3.2.4 Deployment design

Figure 3.5 shows the deployment. Releases are built on the development machine as a `linux/amd64` image tagged with the git commit, then streamed to the server with `docker save | ssh | docker load`. No registry is used, and no source code is kept on the server. Each release migrates the database. Rollback is possible to any of the last five images.

The server runs:

- **PostgreSQL**, in its own container;
- **one-shot `app` containers** started by cron (14 schedule entries, guarded by `flock`);
- **a long-running `web` container** bound to localhost, published through the edge nginx at an HTTPS subdomain.

Two jobs run on the Mac and reach the server's database through an SSH tunnel:

- BSE collection, because BSE blocks the server's IP;
- LLM analysis, which needs an interactive approval and a local Claude Code installation (ADR-013).

![[fig3_5_deployment.png]]

*Figure 3.5: Deployment diagram*

### 3.2.5 Methodology

Figure 3.6 summarises the methodology from data acquisition to weekly retraining. The loop from outcome tracking back to model selection is what makes the system self-evaluating:

- Each Sunday the models are re-selected on all outcomes observed so far.
- The backtest is re-run and stored.
- A performance report is sent.

![[fig3_6_methodology.png]]

*Figure 3.6: Methodology flow*

### 3.2.6 Key design decisions

*Table 3.6: Key architecture decisions (selected from 17 recorded ADRs)*

| ADR | Decision | Reason |
|---|---|---|
| 001 | Modular monolith in Python | One team, shared domain model, simple deployment |
| 002 | Source hierarchy, no-overwrite multi-source records | Official sources outrank aggregators; history is kept |
| 003 | Immutable raw snapshot store before parsing | Reprocessing and audit without re-fetching |
| 004 | NSE: archives only, no website/API automation | NSE site is protected; archives are official and open |
| 005 | Groww website excluded | Terms prohibit storing its data |
| 006 | InvestorGain as unofficial primary for GMP | Only structured GMP history; labelled unofficial |
| 010 | No headless browser | Keeps collection simple, polite and non-evasive |
| 013 | LLM analysis runs locally with human approval | Cost control and data governance; server only queues jobs |
| 014 | PyMuPDF; 6-month document retention | Fast text layer; keep facts and hashes, prune PDFs |
| 015 | Pure-Python, interpretable models | Server CPU cannot run NumPy; small sample favours simple models |
| 016 | Daily pipeline on server cron | Runs without the laptop |
| 017 | Dashboard behind authentication | Write actions (watch, send now) must be protected |

## 3.3 DATA PREPARATION

### 3.3.1 COLLECTING DATA

*Table 3.3: Data sources and their roles*

| Source | Access method | Data used | Tier |
|---|---|---|---|
| BSE IPO API | JSON endpoints (from the Mac) | Issue details, official category-wise subscription, document register | Official |
| SEBI | Filing HTML pages + PDF | DRHP, RHP, addenda and prospectus PDFs | Official (authoritative documents) |
| NSE archives | Static CSV/ZIP files, RSS | Daily bhavcopies (all equities, 2019→), index closes, corporate announcements | Official |
| InvestorGain | Internal JSON API and page data | Historical IPO list (report 377), issue details, daily/intraday GMP, day-wise subscription | Unofficial aggregator |

The HTTP client enforces a per-host rate limit and retries transient errors (5xx, timeouts) with backoff. It treats **401, 403, 429 or a CAPTCHA page as a hard stop** for that source for the rest of the run, with no retry. It refuses cross-site redirects.

The historical backfill fetches InvestorGain pages with 8 seconds between requests and 40 IPOs per night. An earlier attempt at one request per second was refused after about 80 requests, and the design was changed instead of working around the refusal.

### 3.3.2 RECONCILIATION

**Entity resolution** matches the same IPO across sources in three steps:

1. by ISIN;
2. by exchange codes;
3. by a normalised company name with a compatible issue date.

**Value resolution** picks the most authoritative source, then the most recent value. **Discrepancies** beyond per-field tolerances are stored, and shown as data-quality flags. For example, the share count reported by BSE and by InvestorGain for one IPO differed, and the RHP itself contained a sign error in its cash-flow statement, which the verifier caught.

### 3.3.3 FINANCIAL DOCUMENT EXTRACTION

RHPs contain *summary financial information* tables. Extracting them involves four steps:

1. **Page index.** Each PDF page is indexed with its printed page label and a text-layer flag. Section detection finds the standard RHP sections (12 kinds).
2. **Table extraction.** Tables are rebuilt with geometric column bands, which are robust to merged and misaligned cells. The extractor handles multi-row headers, fiscal-period lengths, scale detection (₹ lakh / million / crore, never applied to per-share values), and the basis (consolidated, standalone, restated, pro forma).
3. **Verification.** Nine identity checks verify the extracted facts (for example, *revenue + other income = total income*; *opening cash + net change = closing cash*), with tolerances derived from the printed precision.
   - On the first seven documents, the identity revenue + other income = total income held in **43 of 43** profit-and-loss columns.
   - The only failure in 219 checks was a genuine sign error in one RHP.
   - Across the full store, **6,897 of 7,315 checks (94.3%)** pass. The rest flag document errors or extraction gaps, and the affected facts are never used.
4. **Metrics.** Ratios (revenue and PAT CAGR, margins, ROE, ROCE, debt/equity, OCF/PAT, working-capital days) are computed only from facts that did not fail verification. Each ratio records its formula and inputs.

### 3.3.4 POINT-IN-TIME FEATURES AND OUTCOMES

The prediction timestamp is the eve of listing. *Table 3.4* lists the features. Each uses only data dated strictly before the listing day, and a test checks that post-listing data cannot change a feature.

*Table 3.4: Model features*

| Group | Feature | Notes |
|---|---|---|
| Grey market | GMP as % of issue price; 3-session change; missing indicator | Unofficial; last quote before listing |
| Demand | Total, QIB, NII, retail subscription (log); missing indicator | Final figures only (not used while bidding is open) |
| Issue | Issue size (log), offer-for-sale %, P/E at issue (log) | From exchange data and the RHP |
| Market | Nifty 50 return over 20 and 60 sessions; 20-day volatility | NSE index closes |
| IPO market | Mean listing gain of IPOs listed in the previous 30 days | "Heat" of the IPO market |
| Fundamentals | ROE, PAT margin, revenue CAGR, PAT CAGR, debt/equity, OCF/PAT; missing indicator | Used only by `+fund` model variants |

**Outcomes** are returns against the issue price:

- the listing **open** and **close**;
- the close at the **5th session**;
- the close at **30, 90, 180 and 365 calendar days** (the first session on or after the date).

Prices are matched by ISIN (then symbol) in NSE bhavcopies and **adjusted for corporate actions**. On an ex-date NSE prints the previous close already adjusted, so the ratio `prev_close / previous close` gives the adjustment factor. A horizon that has not been reached is missing, not zero.

**Imputation and scaling** are fitted on each training window only. Missing features are mean-imputed and paired with a missing indicator, so the model can learn that "no GMP quote" is itself informative.

### 3.3.5 THE DATASET

The final dataset contains **501 mainboard IPOs listed from October 2019 to 27 November 2026** (Figure 3.8). Outcomes exist for 475 listing days and fewer IPOs at longer horizons: 468 at 30 days, 423 at 3 months, 385 at 6 months and 355 at 12 months.

![[fig4_1_ipos_per_year.png]]

*Figure 3.8: Mainboard IPOs in the dataset, by listing year*

Figure 3.9 shows the distribution of listing-day returns. It is right-skewed: the median is +12.0%, the tail reaches beyond +100%, and **27% of IPOs closed below the issue price** on listing day.

![[fig4_2_listing_gain_distribution.png]]

*Figure 3.9: Distribution of listing-day returns (n = 475)*

Feature availability is uneven (Figure 3.10):

- Issue size, total subscription and market features exist for almost every IPO.
- **GMP exists for only 45%**: aggregator pages from before 2021 have no GMP history.
- Fundamentals from offer documents exist for 11–40%, depending on the metric.
- Category-wise subscription is almost entirely missing for history, because older aggregator pages hide it. The project uses only what is published and does not fetch hidden data from other endpoints.

This unevenness explains several results in Chapter 5.

![[fig4_3_feature_coverage.png]]

*Figure 3.10: Feature availability across the 501 IPOs*

## 3.4 IMPLEMENTATION

### 3.4.1 MODULE OVERVIEW

The package contains about **24,300 lines of Python** in 15 sub-packages:

- `collectors` (1.7 k lines), `http`, `parsing`, `normalizers`;
- `documents`, `financials` (1.7 k), `offer`, `valuation`, `gmp`;
- `analysis` (LLM pipeline, 1.1 k);
- `prediction` (1.3 k);
- `strategy` (1.2 k);
- `reports`, `web`;
- `services` (8.4 k lines of use-case code shared by the CLI and the web app);
- `database` (3.4 k, including migrations).

The tests add **11,400 lines in 91 test files**.

### 3.4.2 CANDIDATE MODELS

*Table 3.5: Candidate models*

| Kind | Type | Description |
|---|---|---|
| `mean` | Baseline | Training-window mean of the target |
| `gmp` | Baseline (listing targets) | GMP-implied gain; falls back to the mean when there is no GMP quote |
| `valuation` | Baseline | Ridge on P/E, ROE and PAT margin only |
| `ridge` | Candidate | L2-regularised linear regression; α chosen on the last 20% of the window; split-conformal interval |
| `quantile` | Candidate | 10th/50th/90th percentile lines by IRLS, conformalized per group (CQR) |
| `blend` | Candidate (listing, 5 sessions, 30 days) | `quantile` with the median moved toward the GMP-implied gain by a learned weight |
| `…+fund` | Variant | Same model with the six fundamental features added |
| `…@85`, `…@90` | Variant | Conformal margin at the 85% or 90% level (used only if coverage is too low) |
| `logistic` | Classifier | L2 logistic regression for P(listing below issue); optional Platt scaling |

### 3.4.3 WALK-FORWARD VALIDATION WITHOUT LOOK-AHEAD

IPOs are sorted by listing date (Figure 3.7). After a minimum of 120 training samples, each next block of 30 IPOs is predicted by models trained only on samples **whose outcome was observable before the block's first listing date**:

- a listing return is observable on the listing day;
- a 12-month return becomes observable one year later.

Every reported figure is out of sample.

![[fig3_7_walk_forward.png]]

*Figure 3.7: Expanding-window walk-forward validation*

```python
def _folds(rows, target, *, min_train, step):
    """Expanding-window folds in listing order. Each test block of `step` IPOs is
    predicted from the samples whose outcome was observable before the block's
    first listing; blocks with fewer than `min_train` such samples are skipped."""
    out, start = [], min_train
    while start < len(rows):
        test = list(rows[start : start + step])
        train = [s for s in rows[:start] if s.observable(target, test[0].day)]
        if len(train) >= min_train:
            out.append((train, test))
        start += step
    return out
```
*Listing 3.1: Fold construction (`prediction/modelling.py`)*

This rule was added after the project's first backtest revealed the look-ahead problem described in Section 1.4. With the rule, the 12-month evaluation fell from 233 to 143 test IPOs, and its interval coverage from 75% to 70%.

### 3.4.4 CONFORMALIZED QUANTILE REGRESSION WITH GROUP MARGINS

The quantile model fits the 10th, 50th and 90th percentile lines by iteratively reweighted least squares, then calibrates them in four steps:

1. **Split.** Lines are fitted on the first 80% of the training window and scored on the last 20%.
2. **Score.** The conformity score of each held-out IPO is `max(low − y, y − high)`.
3. **Widen.** The interval is widened by the empirical quantile of the scores, at level `⌈(n+1)·0.8⌉/n`. It is never narrowed.

   Because IPOs with and without a GMP quote have very different errors, margins are computed **per group** (the pooled margin is used when a group has fewer than 20 held-out IPOs). This was introduced after a single pooled margin jumped to ±35 points following a data backfill, which widened every interval.
4. **Guard the edges.** If the lines cross for unusual inputs, the interval falls back to the held-out residual quantiles. Each side keeps at least half the held-out error spread on that side. This prevents an interval end from collapsing onto the forecast, which happened for two IPOs in live use.

### 3.4.5 THE GMP BLEND

The first live forecasts showed that the quantile model gave GMP little weight. Most training IPOs pre-date GMP data, so the GMP coefficient was estimated from few examples. The **blend** model fixes this by learning the weight on held-out data:

1. On held-out IPOs that have a GMP quote, it tries moving the median a fraction *w* ∈ {0, 0.25, 0.5, 0.75, 1} of the way to the GMP-implied gain.
2. It keeps the *w* with the lowest absolute error (it uses *w* = 0 when there are fewer than 15 such IPOs).
3. The whole interval shifts with the median, and the conformal margins are then computed on the blended predictions.

```python
def _blended(lines, weight):
    """Median moved `weight` of the way to the GMP-implied gain; unchanged
    where there is no GMP quote."""
    def predict(f):
        mid, low, high = lines(f)
        gmp = f.get("gmp_pct")
        if gmp is None or not weight:
            return mid, low, high
        shift = weight * (float(gmp) - mid)
        return mid + shift, low + shift, high + shift
    return predict

# weight chosen on held-out IPOs with a GMP quote
weight = min(BLEND_WEIGHTS, key=held_mae)
```
*Listing 3.2: The blend (`prediction/modelling.py`)*

For the listing price, the learned weight is currently 1.0: when a GMP quote exists, the forecast median equals the GMP-implied gain. The model adds value in three ways:

- it handles IPOs without a GMP quote better than the baseline's fallback to the mean;
- it provides calibrated, group-specific intervals around GMP;
- it supplies the 5-session and 30-day forecasts, where GMP alone is not a forecast.

Section 5.1 shows how large this value is in each period.

### 3.4.6 MODEL SELECTION, PER-HORIZON INPUTS AND INTERVAL WIDENING

**Adoption rule.** For each of the seven targets, every candidate is evaluated with the same folds. A candidate is adopted only if its out-of-sample MAE is lower than **every** baseline's. A target with fewer than 150 outcomes is marked *insufficient data* and uses the mean.

```python
baselines  = [evaluations[k] for k in kinds if k in BASELINES]
best_base  = min(baselines, key=lambda e: e.mae)
challengers = [evaluations[k] for k in kinds if k not in BASELINES]
best = min(challengers, key=lambda e: e.mae, default=None)
if best is not None and best.n and best.mae < best_base.mae:
    return Choice(target, best.kind, f"{best.kind} MAE {best.mae:.2f} beats "
                  f"the best baseline ({best_base.kind} {best_base.mae:.2f})", evaluations)
return Choice(target, best_base.kind, "no model beat the baseline", evaluations)
```
*Listing 3.3: Adoption rule (`select_model`)*

**Per-horizon inputs.** Adding fundamentals to every model made the short horizons worse: the listing MAE rose from 15.0 to 19.1, because most IPOs lack fundamentals and the extra inputs added noise. Each candidate is therefore trained twice, with and without fundamentals (`+fund`). The adoption rule then keeps fundamentals only where they help out of sample.

**Interval widening.** At 3 and 6 months, the 80% intervals held only 72% of outcomes out of sample, a sign of market drift. For an interval model whose coverage is below 75%, training also evaluates margins at the 85% and 90% conformity levels. It adopts the narrowest one that reaches 78% coverage at a cost of at most 5% in MAE.

```python
COVERAGE_FLOOR, COVERAGE_GOAL, MAE_TOLERANCE, LEVELS = 0.75, 0.78, 1.05, (85, 90)

def choose_level(adopted, tried):          # tried: kind -> (coverage, MAE)
    coverage, mae = tried[adopted]
    if coverage >= COVERAGE_FLOOR:
        return adopted
    for level in LEVELS:
        kind = f"{adopted}@{level}"
        if kind in tried:
            c, m = tried[kind]
            if c >= COVERAGE_GOAL and m <= mae * MAE_TOLERANCE:
                return kind
    return adopted
```
*Listing 3.4: Choosing the conformal level (`services/prediction_models.py`)*

### 3.4.7 PROBABILITY OF LISTING BELOW ISSUE

A separate L2 logistic regression estimates P(listing below issue) from the same features. Each training run also builds a **Platt-scaled** version:

- the logistic model is fitted on the first 80% of the window;
- a one-dimensional logistic regression maps its log-odds to the outcomes of the last 20%;
- the base model is then refitted on all data.

Both versions are scored by walk-forward Brier score, and the one with the lower score is adopted. Forecasts then use that method.

### 3.4.8 CALIBRATION STATUS AND SCENARIOS

Each forecast carries a **calibration status** taken from its model's out-of-sample evaluation, checked in this order:

1. *baseline only*: no model beat the baselines;
2. *biased*: |mean error| > 30% of MAE;
3. *calibrated*: coverage within ±7 points of 80%;
4. *miscalibrated*: otherwise;
5. *insufficient data*: too few outcomes to evaluate.

The strategy engine uses a horizon as evidence only when it is *calibrated*.

Scenario probabilities are interpolated from the conformalized quantiles with exponential tails, so that no scenario is ever exactly 0 or 1:

- for listing: below issue, 0–10%, 10–30%, above 30%;
- for later horizons: below −20%, −20–0%, 0–20%, above 20%.

### 3.4.9 STRATEGY ENGINE

The strategy engine reads only the research profile, so it cannot use data that the profile does not show. Five evidence components turn data into labels using explicit thresholds:

- **fundamentals:** *strong / moderate / weak*;
- **valuation:** *attractive / fair / rich / excessive*, where *excessive* is blocking;
- **demand:** final only after bidding closes;
- **listing outlook:** calibrated forecasts only;
- **structural risk flags.**

Each rule records its input, threshold and direction.

Five strategies are assessed:

- listing-gain participation;
- listing-day exit;
- short term (30 days);
- medium term (3–6 months);
- long term (12 months or more).

The holding strategies are assessed both "at application" and "after listing". Each assessment gives a suitability label, traced reasons, entry and target ranges, risk level, stop conditions, dated catalysts (SEBI lock-in expiries, first results [31]) and downside risks. Missing data never counts as support. A test checks that, over 300 random synthetic cases, fewer than half of listing-gain assessments are *favourable*, so the engine cannot approve everything.

### 3.4.10 AI RESEARCH ANALYST

The server only **queues** LLM jobs; it never runs a model itself (ADR-013). A launchd agent on the Mac asks the user to approve or skip each batch, then runs it through headless Claude Code with three restrictions:

- a strict JSON schema;
- no tools;
- a per-job budget.

Each job receives deterministically selected RHP pages for one task: the business profile, litigation, or auditor remarks. Guardrails reject invented numbers, uncited facts, price targets, recommendations, and unqualified mentions of GMP.

On the first live run, **231 of 236 findings (97.9%) passed citation verification**, at a cost of US$2.74 for 15 jobs. The five failures were caught correctly: a value printed outside its quote, a number written as a word, and a quote cited on the wrong page.

### 3.4.11 DAILY PIPELINE, REPORTS AND NOTIFICATIONS

The `daily run` job executes 12 steps as child processes:

- discovery, GMP and subscriptions;
- document fetch, indexing, extraction and verification;
- financial metrics and offer structure;
- AI job queueing;
- predictions and strategy assessment.

It then builds the report. The report is rendered once as blocks, then as plain text, Telegram HTML and a PDF.

The PDF contains two SVG charts per IPO, drawn in a colour-blind-safe palette:

- the GMP history;
- the forecasts against the issue price, with intervals as bars, the expected value as a dot, and the GMP-implied gain as a diamond.

Telegram and Slack receive a header message, then one message per open or upcoming IPO. Notification rules prevent spam:

- **Recency.** A listing message requires a forecast and a listing within the last 7 days. This rule was added after an early run announced 132 old listings.
- **Pacing.** Telegram sends are paced and retried on HTTP 429.
- **Logging.** Every attempt is logged.

### 3.4.12 WEB DASHBOARD AND MODEL ARTIFACTS

The FastAPI dashboard has six pages: *Today* (open, upcoming and listed IPOs, with a range bar per row), *IPO detail*, *Performance*, *Watchlist*, *Announcements* and *Models*.

Write actions (watch and unwatch, send report now) are protected in four ways:

- HTTP Basic authentication with a scrypt hash;
- an HMAC CSRF token;
- a same-origin check;
- a 5-minute throttle on "send now".

At each training, the adopted model for every target is exported as one JSON file (`ipo-radar-model/1`). The file contains the preprocessing, coefficients or quantile lines, conformal margins, GMP weight, out-of-sample metrics, calibration status, the training-data hash and the code version. A standalone `predictor.py`, using only the standard library, reproduces the deployed predictions exactly. A round-trip test covers every model kind. Other teams can therefore use the models without the database or the package.

## 3.5 KEY CHALLENGES

- **No official API; protected sites.** NSE's website and Groww were out of scope (anti-bot protection and terms). BSE blocks the server's IP, so BSE collection runs from another machine through a tunnel. The aggregator throttled a fast backfill, so it was slowed to 8 s between requests. Every limit was respected rather than bypassed.
- **Heterogeneous PDFs.** Offer documents vary in table layout, scale, basis and quality. Some pages are scanned images without a text layer, and those figures need OCR, which was deferred. Pro forma and subsidiary statements had to be distinguished from restated issuer statements.
- **Missing data.** GMP exists for 45% of historical IPOs. Category-wise subscription is hidden on older pages. Fundamentals exist for at most 40%. Models had to treat "missing" as information, without inventing values.
- **Look-ahead in evaluation.** A subtle leak (training on long-horizon outcomes not yet observable) inflated the first long-horizon results, and had to be found and removed.
- **Market drift.** Models trained mostly on 2020–21 IPOs were too optimistic for 2024–25 IPOs at 6 and 12 months. Conformal guarantees assume exchangeability, which drift violates, so coverage must be monitored and corrected.
- **Legacy hardware.** The 2008 server cannot run NumPy. All modelling is pure Python, and evaluating nine candidates over seven horizons takes about 18 minutes per training run.
- **Responsible output.** Forecasts must not read as advice. Notifications must not spam (the 132-message incident). LLM output must never introduce unverified numbers.

<div style="page-break-after: always;"></div>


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


