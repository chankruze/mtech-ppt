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
