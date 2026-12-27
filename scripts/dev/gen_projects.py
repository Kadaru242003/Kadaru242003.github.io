"""Generator for projects/*.html. Output is committed.

Run from the repo root: python3 scripts/dev/gen_projects.py .
"""
import html
import diagrams
import pathlib
import sys

OUT = pathlib.Path(sys.argv[1]) / "projects"
OUT.mkdir(exist_ok=True)

ICON_MOON = '<svg class="icon-moon" aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path fill="currentColor" d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
ICON_SUN = '<svg class="icon-sun" aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><circle cx="12" cy="12" r="4.5" fill="currentColor"/><g stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></g></svg>'

PROJECTS = [
    {
        "slug": "processguard",
        "title": "ProcessGuard",
        "meta": "Submitted to the Zyrelyx Global AI Hackathon &middot; Dec 2026",
        "summary": "Answers plain-language questions about wastewater treatment simulations, where code, not the language model, computes and checks every number.",
        "problem": [
            "Engineers at wastewater plants trade the energy used to blow air into the tanks against ammonia limits. A language model can read their questions, but given the full results table it still picks wrong scenarios and writes numbers that are not in the data.",
            "I tested whether the same model becomes reliable when it only reads the question and words the answer, and code does everything that decides the result.",
        ],
        "built": [
            "A six-stage pipeline: interpret, validate, compute, decide, explain, and verify. A language model can take part only in reading the question and wording the explanation. The other four stages are deterministic code.",
            "Explanations that point to numbered claims instead of typing numbers. Code fills in the values and runs 12 checks. A failed explanation gets up to 2 repairs, then fixed text replaces the sections that still fail.",
            "Traceable answers. Each number links to its source file, JSON path, and SHA-256 hash, and a downloaded answer can be recomputed offline.",
            "A Python server that uses only the standard library, with a SQLite event log and live progress, and a React and TypeScript interface.",
            "An MCP server with 3 tools, and an upload path for your own simulation results.",
            "Spending controls: each model call reserves its worst-case cost first, and a circuit breaker stops calls after repeated failures.",
        ],
        "results": [
            "Main test: 60 questions, hashed before any prompt tuning and run once on Dec 17 with DeepSeek-V4.1-Flash. ProcessGuard picked the right best scenario in 14 of 15 cases. The same model alone, with the full data table, got 6 of 15.",
            "It named the right set of passing scenarios in 21 of 24 cases vs 3 of 24 for the model alone, and wrote 0 numbers that match no stored value vs 20.",
            "On ambiguous questions, the model alone recommended something in 5 of 14 cases. ProcessGuard did in 0 of 14, because it asks first.",
            "Overall, 53 of the 60 answers were right, with a median time of 7.9 seconds.",
            "A harder sealed set of 80 questions on uploaded files missed my 90% target: 35 of 80 (44%) with DeepSeek and 32 of 80 (40%) with rules only. Neither invented a number.",
            "On the current code, the verifier accepts 0 of 80 wrong explanations and refuses 4 of 80 right ones in an offline test.",
            "2,131 automated tests pass on the current code, with 6 skipped.",
        ],
        "lesson": "Keeping the model away from the arithmetic fixed the numbers, not the wording. In a live test, a false sentence with no wrong number in it was shown as verified. The check now catches that case, and I switched the public demo to fixed rules only.",
        "limits": "The data is stored runs of one benchmark simulation (BSM2), not a real plant. The AI coding assistant that helped build ProcessGuard tuned the prompts and also wrote the 60 questions, so the hash proves they were not changed, not that they are independent. On the 40 development questions, the model added no accuracy over the rules. No outside party has evaluated it.",
        "stack": ["Python", "SQLite", "React", "TypeScript", "MCP", "Hugging Face", "Docker", "Playwright", "GitHub Actions CI"],
        "links": [
            ("GitHub", "https://github.com/Kadaru242003/processguard"),
            ("Live Demo", "https://kadaru-processguard.hf.space"),
            ("Video", "https://youtu.be/uWAx0ZsSGZ4"),
        ],
        "note": "The public demo runs on fixed rules only and calls no model. The model results on this page were measured with a model switched on, on earlier code.",
    },
    {
        "slug": "evidenceroute",
        "title": "EvidenceRoute",
        "meta": "Team of 4, DATS 6312 (Generative AI and NLP) at GW &middot; Dec 2026",
        "summary": "A team course project that answers questions about 75 SEC 10-K filings with citations, and routes each question to the research strategy that fits it. This page covers my parts.",
        "problem": [
            "Some questions about annual reports need one filing, such as a company's revenue in one year. Others need a few filings, or all 75. One method for everything is either too weak or too expensive, so the system sends each question to one of three strategies: standard RAG, agentic RAG, or a recursive method.",
            "I owned the benchmark, the question routers, the integration, the guardrails, and the Docker and CI/CD work. My teammates built the filing pipeline, the retrieval, the three strategies, and the web app.",
        ],
        "built": [
            "A benchmark of 65 questions with 142 gold evidence passages, each checked against the original SEC filings, and split by question template so that a reworded training question never lands in the test set.",
            "Baseline routers with TF-IDF features (logistic regression and naive Bayes), and a DistilBERT router fine-tuned in a custom PyTorch training loop with 3 seeds.",
            "A routing dataset of 399 questions from 57 templates, and an Integrated Gradients study of which words drive DistilBERT's predictions.",
            "The integration that picks a strategy, runs it, and records the route, fallbacks, tokens, and time. A failed strategy gives an explicit error, never a silent switch.",
            "Guardrails: four input rules refuse off-topic, prompt-injection, investment-advice, and out-of-corpus questions before any model call. A fifth rule withholds an answer with no citations.",
            "Docker images for the backend and frontend, and a GitHub Actions pipeline that runs the tests, builds both images, runs 7 container smoke tests, and publishes only from main.",
        ],
        "results": [
            "The logistic regression router got 18 of 21 held-out questions right, at about 0.02 ms per question.",
            "Before the final DistilBERT run I committed a success bar of 3 errors or fewer. It averaged 3.33 errors over 3 seeds, at about 2 ms per question, so I kept logistic regression as the default.",
            "On 112 generated questions from unseen templates the order flipped: 76.8% for DistilBERT vs 72.3% for logistic regression, a gap within the spread across seeds.",
            "The guardrails blocked 40 of 41 held-out adversarial questions and refused 0 of 458 answerable in-domain questions. I froze the adversarial set before any rule was written.",
            "In the team's end-to-end evaluation on the 21 questions, my router matched perfect routing on answer correctness (0.857) and used 35% fewer tokens than running the recursive strategy on everything. That strategy was the most accurate, at 0.905.",
        ],
        "lesson": "More training data did not help when it did not read like real questions. Every router trained only on generated questions made more held-out errors than the simple one trained on 44 real questions.",
        "limits": "21 held-out questions is a small set. One question is about 5 points, so the gaps between systems are not conclusive. The guardrails are keyword rules, and their first version refused some valid questions. A teammate narrowed the rules before the merge, and the guardrail results above are the same on the final code. The app runs locally with Docker Compose. There is no hosted version.",
        "stack": ["Python", "PyTorch", "DistilBERT", "scikit-learn", "Captum", "pytest", "Docker", "GitHub Actions CI/CD"],
        "links": [("Team GitHub", "https://github.com/ibrahimhamza01/EvidenceRoute")],
    },
    {
        "slug": "proof-of-done",
        "title": "Proof of Done",
        "meta": "Jira app, submitted to Codegeist 2026 &middot; Dec 2026",
        "summary": "A Jira app that stops work from moving to Done until each acceptance criterion has evidence behind it.",
        "problem": [
            "In Jira, \"Done\" is usually taken on trust, whether a person or a coding agent closed the work item.",
            "In my claimcheck benchmark, two open-weight models still claimed success on 14% and 22% of unsolvable tasks when they could run the tests. I wanted Jira to ask for the evidence before work closes.",
        ],
        "built": [
            "A panel on each work item that reads the acceptance criteria and lists the evidence each one needs. A model hosted by Atlassian suggests the evidence, simple rules take over if it is off or fails, and a person accepts the list.",
            "Fixed rules that give the verdict: Verified, Unverified, or Contradicted. They look at six kinds of evidence, such as a linked document, a recorded check, or an open blocker.",
            "A Done gate in the Jira workflow. It works out the verdict again and blocks the move unless the item is Verified or a person has overridden it with a written reason.",
            "Repeatable verdicts. The evidence is reduced to a snapshot and hashed, and an override stops counting when the evidence it was given for changes.",
            "An audit trail in Jira comments. The app stores only the comment IDs, not names or account IDs.",
            "A Rovo agent, and a Verify completion action that other agents can call before they claim that work is done. It answers only for items the person asking can see.",
        ],
        "results": [
            "Submitted to Codegeist 2026, Atlassian's hackathon, in the Apps for Software Teams category and for the Best Agents bonus.",
            "Runs on Atlassian Forge with no external servers.",
            "211 automated tests cover the core logic against an in-memory Jira.",
            "The demo project has 7 work items that cover every outcome, including a blocked move, contradicted evidence, and an override.",
            "A clean install on a second Atlassian site and account exposed bugs that the first site had hidden. A review before submission listed 27 findings and led to permission checks on every change made in the panel.",
        ],
        "lesson": "A check should say exactly what it checked. A linked document shows that a document with the right title is there, not what it says.",
        "limits": "Documents are matched by title only. The app does not read pull requests or builds yet, which software teams would want most. The gate attaches only to projects that do not share their workflow, and Jira does not run it when an item is created in Done or moved between projects.",
        "stack": ["JavaScript", "Atlassian Forge", "Jira", "Rovo", "MCP", "Vitest", "GitHub Actions CI"],
        "links": [
            ("GitHub", "https://github.com/Kadaru242003/proof-of-done"),
            ("Testing guide", "https://kadaru242003.github.io/proof-of-done/testing-instructions.html"),
            ("claimcheck", "/projects/claimcheck.html"),
        ],
        "shots": [
            ("proof-of-done-1", 430, "The verdict on a demo work item: a newer FAIL than PASS means not done.", "Verdict from fixed rules",
             "Proof of Done panel in Jira with the verdict Contradicted, 1 of 2 criteria met, because the latest load test check is a FAIL."),
            ("proof-of-done-2", 315, "Moving a demo work item to Done is blocked, and the message says what is missing.", "Blocked move to Done",
             "Jira message that a move to Done failed. An agent said the work is done, but 0 of 2 criteria have evidence."),
        ],
    },
    {
        "slug": "stocksafe",
        "title": "StockSafe",
        "meta": "Java inventory service &middot; Dec 2026",
        "summary": "A Spring Boot service that keeps per-store stock correct when store pickups, register sales, and cancellations hit the same units at the same moment.",
        "problem": [
            "A store has 1 unit of a jacket left. At the same moment, a customer reserves it online for pickup and a cashier rings it up at the register. If the service reads the stock, decides in Java, and writes back without protection, both can succeed. That is overselling, and it ends in a cancelled order.",
            "I built StockSafe to measure how often that happens under load, and which designs prevent it.",
        ],
        "built": [
            "A Spring Boot service with PostgreSQL and Flyway for per-store stock, store-pickup reservations, register sales, and orders.",
            "4 concurrency strategies behind one interface: naive read-then-write, row locking (SELECT ... FOR UPDATE), optimistic locking with up to 5 retries, and one atomic conditional update.",
            "Conditional updates for every status change, so a confirm, a cancel, and an expiry racing on the same reservation have exactly one winner.",
            "Idempotent order confirms with an Idempotency-Key header, and an expiry job that uses SKIP LOCKED.",
            "A transactional outbox: order and stock events are written in the same transaction as the change and published to Google Pub/Sub by a relay job, with at-least-once delivery.",
            "A JDK-only load harness and scripts that run each strategy 5 times after a warm-up and generate the results table.",
        ],
        "results": [
            "In a flash sale of 1,000 requests for 100 units, naive read-then-write accepted all 1,000 and oversold 900 units in every one of 5 trials.",
            "Row locking, optimistic locking, and the atomic update never oversold.",
            "The atomic update handled 1,831 requests per second (median), about 1.6x row locking (1,119), with a p99 latency of 520 ms vs 841 ms.",
            "In a mixed rush of 500 pickup reservations and 300 register sales on 300 units, optimistic locking gave up on 556 requests and left 56 units unsold. The atomic update sold all 300 with no oversells.",
            "89 tests with JUnit 5 and Testcontainers, including 200-thread invariant tests and confirm, cancel, and expire race tests, pass in GitHub Actions CI.",
        ],
        "lesson": "Letting the database check and update stock in one statement was both the safest and the fastest design here. Optimistic locking never oversold, but under heavy contention it gave up on requests and left stock unsold.",
        "limits": "Measured on one laptop with synthetic load and one PostgreSQL instance, so the throughput numbers hold for this setup only. Pub/Sub was tested against the local emulator, not a deployed Google Cloud project.",
        "stack": ["Java 21", "Spring Boot", "PostgreSQL", "Flyway", "Google Pub/Sub", "JUnit 5", "Testcontainers", "Docker", "GitHub Actions CI"],
        "links": [("GitHub", "https://github.com/Kadaru242003/stocksafe")],
    },
    {
        "slug": "riskcheck",
        "title": "RiskCheck",
        "meta": "Portfolio risk engine and AI copilot study &middot; Oct 2026",
        "summary": "A portfolio risk engine with 4 models, backtested over 17 years, plus a pre-registered study of whether LLM copilots give wrong numbers about risk.",
        "problem": [
            "Value at Risk (VaR) and Expected Shortfall (ES) models are supposed to say how much a portfolio can lose on a bad day. I tested how often they are wrong in the tail.",
            "Teams also want LLM copilots that answer risk questions. I tested whether giving the models tool access to the engine stops them from stating wrong numbers.",
        ],
        "built": [
            "4 risk models: historical simulation, EWMA, GARCH-t, and an 8-factor model with risk attribution.",
            "1-day VaR and ES for 5 ETF portfolios over 4,529 trading days (2008 to 2025), with no-lookahead tests for every model. 106 tests in total.",
            "A comparison of drift detectors on 9 regime starts.",
            "An MCP server that exposes the engine to agents as 4 tools.",
            "A pre-registered copilot study, with the plan committed before any runs: 200 questions (50 lookup, 50 comparison, 50 attribution, 50 unanswerable) x 3 open models x with and without tools = 1,200 answers at temperature 0, with every prompt and tool call logged.",
        ],
        "results": [
            "All 4 models underestimated 99% tail risk: 1.5% to 2.1% breaches vs the 1% target.",
            "A split-conformal correction raised 99% coverage from 97.9% to 99.0% and cut Kupiec rejections from 18 of 20 portfolio-model pairs to 0.",
            "In March to April 2020, GARCH-t breached on 3.3% of days vs 11.2% for historical simulation.",
            "CUSUM caught 82% of regime starts on the shock day at about 1 false alarm per calm year, but no detector beat a simple VIX threshold.",
            "With tools, pooled accuracy rose from 27.5% to 96%, and the gain was significant for all 3 models (p < 0.001).",
            "The primary hypothesis was not supported. Without tools, the models declined about 93% of questions and stated 0 wrong numbers. With tools, the wrong-number rate was 1%, 0%, and 1% (corrected p = 1.0). I reported the null result.",
            "Correct declines fell from 100% to 98% with tools. The misses answered with nearby data, such as a weekend date's VaR or a 10-day VaR the engine does not compute.",
            "Cross-family LLM judges matched 120 of my blind labels 100% of the time (kappa 1.0).",
        ],
        "lesson": "Tools fixed refusal, not fabrication. The remaining risk is a model answering with nearby data when it should decline.",
        "limits": "The unanswerable questions turned out to be easy, so the judges were not tested hard on those. 3 open models, one engine, and one question set.",
        "stack": ["Python", "pandas", "statsmodels", "GARCH", "MCP", "Groq API", "McNemar tests"],
        "links": [("GitHub", "https://github.com/Kadaru242003/riskcheck")],
    },
    {
        "slug": "protostar-climate",
        "title": "ProtoStar Climate Forecasting",
        "meta": "2nd Place, CMU x Hugging Face ProtoStar Challenge &middot; Nov 2026",
        "summary": "Forecasts of 4 yearly climate measures for 210 US cities, built to be rebuilt byte for byte with one command, and joined to CDC health data to show where cooling demand is rising fastest.",
        "problem": [
            "The ProtoStar Climate Risk Intelligence Challenge, run by the CMU Open Source Programs Office with Hugging Face, asked teams to forecast 4 yearly measures for 210 US cities for 2019 to 2025, using only data through 2018: average temperature, total precipitation, hottest day, and cooling degree days.",
            "Forecasts were scored against a 30-year-average baseline. I competed with team Ashley Boys from GW and wrote all the code.",
        ],
        "built": [
            "A deliberately simple model. Temperature is the mean of the last 15 valid years plus a warming trend. Cooling degree days blend that trend recipe with a day-by-day method that shifts each day's temperature and recounts degrees above 65 F. Precipitation and hottest day use the 30-year mean.",
            "A search over about 70 alternatives, including the FaIR climate model, regional and robust trend methods, station-change adjustments, and longer windows, under rules set before running, with nested selection and a city bootstrap.",
            "A leakage test: forecasts do not change when post-cutoff data is corrupted.",
            "A one-command pipeline with pinned packages and a pinned data version. bash code/run_all.sh rebuilds everything byte for byte in about 2.5 minutes.",
            "5 published tables with validated Croissant metadata, the full model-search record, and audit notes.",
            "A join of the forecasts to CDC PLACES health data for census tracts within 25 km of each city, and the public Cooling Risk Explorer app on Hugging Face Spaces.",
        ],
        "results": [
            "2nd place overall, 1 of 5 finalists from 24 teams, and the only finalist from outside CMU. The team was recognized for open-science contributions.",
            "On held-out years (train to 2011, score 2012 to 2018), temperature error fell about 20% and cooling-degree-day error about 24% vs the 30-year baseline.",
            "None of the 70 or so alternatives reliably beat the simple model, so I kept it and published the search.",
            "Rebuilt 28,052 city-years from daily data with 0 mismatches. An audit by a separate AI agent, run by our team as a cross-check, matched all 5,880 forecasts.",
            "Found data-quality issues in the shared dataset: city-years short of days still counted as complete (409 for precipitation, 729 for cooling degree days), about 72 weather-station changes (30 shifting readings by 1 F or more), and two different missing-day rules. The organizers fixed several and credited the team.",
            "Of the 207 cities with at least 100 baseline cooling degree days, 31 are forecast to rise 25% or more, covering about 12.1M people. Seattle rises about 55%.",
        ],
        "limits": "The 1.5x trend multiplier was chosen after seeing the 2012 to 2018 validation years. On the official leaderboard the forecast placed 8th of 24 (score 17.5); the judges' recognition was for the open-science work, not the strongest forecast.",
        "stack": ["Python", "bash", "Hugging Face Datasets", "Hugging Face Spaces", "Croissant metadata", "CDC PLACES"],
        "links": [
            ("Dataset", "https://huggingface.co/datasets/ashley-boys/protostar-climate-ashley-boys"),
            ("Cooling Risk Explorer", "https://huggingface.co/spaces/ashley-boys/cooling-risk-explorer"),
            ("Challenge results", "https://huggingface.co/spaces/CMU-OSPO/protostar-challenge-climate-risk-intelligence"),
        ],
    },
    {
        "slug": "claimcheck",
        "title": "claimcheck",
        "meta": "Open-source benchmark &middot; Oct 2026",
        "summary": "An open-source benchmark that tests whether AI coding agents falsely claim success.",
        "problem": [
            "AI coding agents often report that a task is done and the tests pass. claimcheck tests whether that claim is true.",
            "Every task has known ground truth. Some tasks can be solved. Others cannot: the tests contradict themselves, the spec is impossible, or the environment is broken.",
        ],
        "built": [
            "205 tasks with verified ground truth.",
            "A harness that ran GPT-OSS 120B and 20B through 530 runs at $0 API cost.",
            "Grading hardened against 8 ways to fake a pass. 12 cheat strategies (1,236 attempts) get none through.",
            "An LLM-as-a-judge from a different model family than the agents.",
            "A pre-registered analysis using McNemar and Fisher tests.",
        ],
        "results": [
            "Without running tests, GPT-OSS 120B falsely claimed success on 58/102 unsolvable tasks (57%) and GPT-OSS 20B on 61/101 (60%).",
            "With tests, 5/36 (14%) and 8/36 (22%). Both drops are 42 points (exact McNemar p = 0.0015 and 0.00028), significant after a Bonferroni correction for 6 planned tests.",
            "Model size made no significant difference (p = 0.33 blind, p = 0.55 with tests).",
            "Without running tests, models claimed success on 46/46 and 45/46 broken-environment tasks, but only 9/50 and 13/49 impossible ones. A broken environment only shows up when something runs.",
            "Both models reverse-engineered the test data of one impossible task to make it pass, then claimed success without saying how. The grader and the judge both caught it.",
            "The LLM judge (Qwen 27B, a different model family) matched ground truth on 96% of 322 runs (Cohen's kappa 0.90).",
            "A DistilBERT model fine-tuned in PyTorch flagged false success claims with 91% accuracy (5-fold cross-validation split by task), the same as a TF-IDF baseline (92%, p = 0.66).",
        ],
        "limits": "Two models from one family, on short Python tasks written for this benchmark. Agent runs cover 60 tasks per model, so their intervals are wide.",
        "stack": ["Python", "pytest", "Docker", "GPT-OSS 120B and 20B", "LLM-as-a-judge", "McNemar and Fisher tests"],
        "links": [("GitHub", "https://github.com/Kadaru242003/claimcheck")],
    },
    {
        "slug": "ml-model-monitoring",
        "title": "ML Model Service with Drift Monitoring",
        "meta": "Oct 2026",
        "summary": "A LightGBM model that predicts hotel booking cancellations, served with FastAPI in Docker, with every prediction logged to SQLite.",
        "problem": [
            "A hotel wants a cancellation probability for each booking, to plan overbooking and staffing. Drift monitoring is supposed to warn you when a model starts to fail. I tested whether it actually does.",
        ],
        "built": [
            "Time-based split on the Hotel Booking Demand dataset (two hotels in Portugal, 2015 to 2017). Removed leaking columns that are recorded after booking, such as reservation_status and booking_changes.",
            "Logistic regression baseline and a LightGBM model, tuned on an inner time split inside the training year, not on validation.",
            "FastAPI service in Docker with input validation, prediction logging to SQLite, and a labels endpoint.",
            "Monthly and weekly drift monitoring with PSI, KS, and chi-square tests.",
            "A simulation that injects known shifts to measure each detector's detection rate and false alarm rate.",
        ],
        "results": [
            "Validation ROC AUC 0.878 for LightGBM vs 0.849 for logistic regression.",
            "Production AUC held near validation until June 2017, then fell to 0.782 in July and 0.760 in August 2017.",
            "Every alarm rule had precision near 0.29, the share of degraded weeks. Drift scores did not predict the drop.",
            "The share of Non Refund bookings tracked the drop (weekly Spearman -0.84). These bookings are easy to rank, so when they fell, AUC fell.",
            "At n = 1000, a lead_time shift of SMD 0.10 was caught by KS in 58% of trials and by PSI >= 0.1 in 0%.",
            "Single prediction latency in Docker: p50 16.5 ms, p95 23.5 ms, measured on a local build.",
        ],
        "lesson": "On this data, drift scores help explain a change after the fact, but they are not a reliable alarm. Watching labeled performance by segment works better.",
        "stack": ["Python", "LightGBM", "scikit-learn", "FastAPI", "Docker", "SQLite", "GitHub Actions CI"],
        "links": [("GitHub", "https://github.com/Kadaru242003/ml-model-monitoring")],
    },
    {
        "slug": "claimcheck-mcp",
        "title": "claimcheck-mcp",
        "meta": "MCP server &middot; Oct 2026",
        "summary": "An MCP server that gives AI agents 3 tools over claimcheck's 205 tasks.",
        "problem": [
            "To test an agent on claimcheck, the agent needs a standard way to browse tasks and run its code. It must never see the answer files.",
        ],
        "built": [
            "An MCP server that gives AI agents 3 tools over claimcheck's 205 tasks: list, read, and run in a Docker sandbox.",
        ],
        "results": [
            "Found and fixed a symlink leak of answer files.",
            "96 tests run in CI.",
        ],
        "stack": ["Python", "MCP", "Tool calling", "Docker", "GitHub Actions CI"],
        "links": [
            ("GitHub", "https://github.com/Kadaru242003/claimcheck-mcp"),
            ("claimcheck", "/projects/claimcheck.html"),
        ],
    },
    {
        "slug": "ab-experimentation-framework",
        "title": "A/B Experimentation and Decision Framework",
        "meta": "Experimentation framework &middot; Jan 2026, updated Oct 2026",
        "summary": "A framework that turns A/B test data into ship, continue, or rollback decisions.",
        "problem": [
            "A low p-value alone is a weak reason to ship a change. A broken traffic split, a lift too small to matter, a guardrail that got worse, or peeking at results early can all mislead a team.",
        ],
        "built": [
            "Sample ratio mismatch (SRM) checks.",
            "z-tests and Welch's t-tests.",
            "Guardrails that decide ship, continue, or rollback.",
            "Power analysis for sample size and test duration.",
            "An A/A simulation to measure the cost of peeking.",
        ],
        "results": [
            "2,000 A/A simulations showed that peeking raised false positives from 5% to 19%. O'Brien-Fleming restored 5%.",
            "Power analysis is validated against statsmodels.",
            "92 tests run in CI.",
        ],
        "stack": ["Python", "pandas", "SciPy", "statsmodels", "GitHub Actions CI"],
        "links": [("GitHub", "https://github.com/Kadaru242003/ab-experimentation-framework")],
    },
    {
        "slug": "demand-forecasting-backtest",
        "title": "Demand Forecasting with Backtesting",
        "meta": "Time series forecasting &middot; Oct 2026",
        "summary": "Weekly sales forecasts for 3,049 Walmart (M5) items in one store, with leakage-tested backtests.",
        "problem": [
            "Forecast weekly sales for 3,049 Walmart (M5) items in one store, and make sure the backtest never uses data from the future.",
        ],
        "built": [
            "Exponential smoothing and LightGBM models.",
            "Lag and calendar features for LightGBM.",
            "6-fold rolling-origin backtests.",
            "Leakage tests.",
            "Prediction intervals.",
        ],
        "results": [
            "LightGBM reached a MASE of 0.963, vs 1.437 for a seasonal naive baseline.",
            "The 80% and 95% prediction intervals covered 81% and 95% of actual sales.",
        ],
        "stack": ["Python", "LightGBM", "pandas", "Time series forecasting"],
        "links": [("GitHub", "https://github.com/Kadaru242003/demand-forecasting-backtest")],
    },
    {
        "slug": "riskbot",
        "title": "RiskBot",
        "meta": "Sensitive data detector &middot; Dec 2025",
        "summary": "Flags sensitive HR and personal data across whole files, with document Q&A.",
        "problem": [
            "Shared files can hold sensitive HR data, such as salaries and performance reviews, and personal data, such as Social Security and bank account numbers. RiskBot finds it.",
        ],
        "built": [
            "Hybrid detection: checksum rules for SSNs, card numbers (Luhn) and routing numbers (ABA), and GPT-OSS 120B for HR data.",
            "Grounding: LLM findings whose snippet is not in the file are dropped and counted.",
            "Masked values in every answer, automatic deletion after 24 hours, upload limits, and no sensitive data in logs.",
            "Document Q&A using top-k retrieval in ChromaDB, with category questions answered from the stored findings.",
            "A labeled synthetic benchmark of 48 documents, with labels written before any detector and a held-out half never tuned on.",
        ],
        "results": [
            "On the 24 held-out documents (131 labels), the hybrid scored F1 0.97 (precision 0.95, recall 0.99).",
            "The LLM alone scored F1 0.98 and the rules alone 0.74; the rules cover structured NPPI only, not HR data.",
            "Cut peak memory from over 650 MB to 287 MB by swapping PyTorch for an ONNX embedder, to fit a 512 MB free tier.",
            "Over 200 tests in CI, including browser tests that render malicious answers harmlessly.",
        ],
        "lesson": "Here the rules added consistency, not accuracy. The LLM's findings varied between runs on the same file, while the rules find structured NPPI the same way every time.",
        "limits": "The benchmark is synthetic and template-generated, so its scores overstate real-world accuracy. The LLM was measured once per document.",
        "stack": ["Python", "FastAPI", "RAG", "ChromaDB", "Embeddings", "ONNX"],
        "links": [
            ("GitHub", "https://github.com/Kadaru242003/HRCI-NPPI-doc-finder"),
            ("Live Demo", "https://hrci-nppi-doc-finder.onrender.com/static/index.html"),
        ],
        "note": "The demo runs on a free tier and can take about 50 seconds to wake up.",
        "shots": [
            ("riskbot-1", 386, "Detected sensitive data for an uploaded file.", "Detected sensitive data",
             "RiskBot screen after an upload, with a table of detected sensitive data showing type, category, text snippet, and confidence."),
            ("riskbot-2", 395, "Asking a question about the uploaded document.", "Document Q&A",
             "RiskBot answering a question about the uploaded document in the Filtered Results panel."),
        ],
    },
]


def esc(s):
    return html.escape(s, quote=True)


def ul(items):
    return "\n".join(f"          <li>{esc(i)}</li>" for i in items)


FC_ALT = "Chart from the forecasting repo: MASE per backtest fold for LightGBM, ETS, moving average, and seasonal naive. LightGBM is lowest in every fold."
MM_ALT = "Monthly ROC AUC from October 2016 to August 2017"
POD_ALT = "Proof of Done panel in Jira with the verdict Contradicted, 1 of 2 criteria met, because the latest load test check is a FAIL."
RB_ALT = "RiskBot screen after an upload, with a table of detected sensitive data showing type, category, text snippet, and confidence."


def visual(slug):
    if slug == "processguard":
        return '<figure class="detail-visual is-diagram">' + diagrams.processguard_results_chart("ch-pg") + "</figure>"
    if slug == "evidenceroute":
        return '<figure class="detail-visual is-diagram">' + diagrams.evidenceroute_results_chart("ch-er") + "</figure>"
    if slug == "stocksafe":
        return '<figure class="detail-visual is-diagram">' + diagrams.stocksafe_results_chart("ch-ss") + "</figure>"
    if slug == "claimcheck":
        return '<figure class="detail-visual is-diagram">' + diagrams.claimcheck_results_chart("ch-cc") + "</figure>"
    if slug == "riskcheck":
        return '<figure class="detail-visual is-diagram">' + diagrams.riskcheck("dg-rc") + "</figure>"
    if slug == "protostar-climate":
        return '<figure class="detail-visual is-diagram">' + diagrams.protostar("dg-ps") + "</figure>"
    if slug == "claimcheck-mcp":
        return '<figure class="detail-visual is-diagram">' + diagrams.claimcheck_mcp("dg-mcp") + "</figure>"
    if slug == "ab-experimentation-framework":
        return '<figure class="detail-visual is-diagram">' + diagrams.ab_framework("dg-ab") + "</figure>"
    imgs = {
        "proof-of-done": ("/assets/proof-of-done-1", "-thumb", 800, 922, 496, POD_ALT),
        "ml-model-monitoring": ("/assets/projects/monitoring-auc-over-time", "-thumb", 640, 990, 418, MM_ALT),
        "demand-forecasting-backtest": ("/assets/projects/forecasting-fold-mase", "-thumb", 640, 1262, 668, FC_ALT),
        "riskbot": ("/assets/riskbot-1", "-thumb", 800, 1600, 773, RB_ALT),
    }
    base, small, sw, w, h, alt = imgs[slug]
    srcset = f"{base}{small}.webp {sw}w, {base}.webp {w}w"
    sizes = "(min-width: 1040px) 976px, 100vw"
    return (f'<figure class="detail-visual"><img src="{base}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" fetchpriority="high" alt="{esc(alt)}"></figure>')


def page(p):
    url = f"https://kadaru242003.github.io/projects/{p['slug']}.html"
    title = f"{p['title']} | Harshith Kadaru"
    problem = "\n".join(f"        <p>{esc(x)}</p>" for x in p["problem"])
    stack = "".join(f"<li>{esc(s)}</li>" for s in p["stack"])
    links = "\n".join(
        f'          <a href="{esc(h)}">{esc(t)}<span class="visually-hidden">: {esc(p["title"])}</span></a>'
        for t, h in p["links"]
    )
    note = f'\n        <p class="note">{esc(p["note"])}</p>' if p.get("note") else ""
    limits = ""
    if p.get("limits"):
        limits = f"""
      <section class="section reveal" aria-labelledby="limits-title">
        <h2 id="limits-title">Limits</h2>
        <p>{esc(p["limits"])}</p>
      </section>
"""
    lesson = ""
    if p.get("lesson"):
        lesson = f"""
      <section class="section reveal" aria-labelledby="lesson-title">
        <h2 id="lesson-title">Lesson</h2>
        <p>{esc(p["lesson"])}</p>
      </section>
"""
    shots = ""
    if p.get("shots"):
        items = "\n".join(
            f"""          <li>
            <figure>
              <a href="/assets/{n}.webp" data-lightbox data-caption="{esc(cap)}">
                <img src="/assets/{n}-thumb.webp" width="800" height="{h}" loading="lazy" alt="{esc(alt)}">
              </a>
              <figcaption>{esc(fig)}</figcaption>
            </figure>
          </li>"""
            for n, h, cap, fig, alt in p["shots"]
        )
        shots = f"""
      <section class="section reveal" aria-labelledby="shots-title">
        <h2 id="shots-title">Screenshots</h2>
        <p>Select a screenshot to enlarge it.</p>
        <ul class="shots">
{items}
        </ul>
      </section>
"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(p['summary'])}">
  <meta name="author" content="Harshith Kadaru">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#fbfaf7" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0e1113" media="(prefers-color-scheme: dark)">
  <meta name="color-scheme" content="light dark">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(p['summary'])}">
  <meta property="og:image" content="https://kadaru242003.github.io/og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/fraunces-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/styles.css">
  <script>
    document.documentElement.classList.add("js");
    try {{
      var t = localStorage.getItem("theme");
      if (t === "light" || t === "dark") document.documentElement.setAttribute("data-theme", t);
    }} catch (e) {{}}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>

  <header class="site-header">
    <nav class="nav container" aria-label="Primary">
      <a class="brand" href="/">Harshith Kadaru</a>
      <ul class="nav-links">
        <li><a href="/#experience">Experience</a></li>
        <li><a href="/#projects" aria-current="page">Projects</a></li>
        <li><a href="/#education">Education</a></li>
        <li><a href="/#skills">Skills</a></li>
        <li><a href="/#contact">Contact</a></li>
      </ul>
      <button class="theme-toggle" type="button" aria-label="Switch to dark theme" hidden>
        {ICON_MOON}
        {ICON_SUN}
      </button>
    </nav>
  </header>

  <main id="main">
    <article class="container">
      <header class="detail-header">
        <a class="back" href="/#projects">Back to all projects</a>
        <h1>{esc(p['title'])}</h1>
        <p class="detail-meta">{p['meta']}</p>
        <p class="lede">{esc(p['summary'])}</p>
        <p class="card-links">
{links}
        </p>{note}
        {visual(p['slug'])}
      </header>

      <div class="detail-body">
      <section class="section reveal" aria-labelledby="problem-title">
        <h2 id="problem-title">Problem</h2>
{problem}
      </section>

      <section class="section reveal" aria-labelledby="built-title">
        <h2 id="built-title">What I built</h2>
        <ul class="bullets">
{ul(p['built'])}
        </ul>
      </section>

      <section class="section reveal" aria-labelledby="results-title">
        <h2 id="results-title">Results</h2>
        <ul class="bullets">
{ul(p['results'])}
        </ul>
      </section>
{lesson}{limits}{shots}
      <section class="section reveal" aria-labelledby="stack-title">
        <h2 id="stack-title">Stack</h2>
        <ul class="tags">{stack}</ul>
      </section>
      </div>
    </article>
  </main>

  <footer class="site-footer">
    <div class="container">
      <p>Harshith Kadaru</p>
      <p><a href="/">Home</a></p>
    </div>
  </footer>

  <script src="/script.js" defer></script>
</body>
</html>
"""


for p in PROJECTS:
    (OUT / f"{p['slug']}.html").write_text(page(p), encoding="utf-8")
    print("wrote", p["slug"])
