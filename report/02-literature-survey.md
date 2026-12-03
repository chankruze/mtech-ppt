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
