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
