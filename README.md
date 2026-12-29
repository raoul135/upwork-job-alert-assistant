![Blue glass and steel links representing the alert, evidence and decision](assets/cover.jpg)

# Upwork Job Alert Assistant

**[Advanced demo · Would you send the proposal?](https://raoul.pages.dev/upwork-automater#advanced)** · [Recorded measurements](measurement.json)

**[Would you apply at 86/100?](https://raoul.pages.dev/upwork-automater#experiment)** · [Run locally with PowerShell](#run-locally-with-powershell)

A retailer offered **$1,800** to reconcile orders and inventory. The assistant recommended applying. I kept the job under review until I could check two redacted exports for a shared item code. A product name alone could match two different lamps.

![The review dashboard shows an 86 decision score, 84 for the opportunity and 88 for fit. The job is still in Reviewing.](assets/review.png)

*Fictional alert in the running dashboard. The original interface uses the project’s earlier name.*

## Field test

One CRM alert produced 48 search results across six queries, 10 proposal evidence entries and 11 flagged claims. The report still required a person to review the draft.

I separated the evidence check from the job score. A project can be a reasonable fit while a sentence in the proposal still lacks support.

The [published evaluator](tests/test_model_evaluation_v2.py) checks for recognised citation IDs and explicitly forbidden claims. The exercise tests both using an invented CRM brief. An accepted ID alone cannot establish that a sentence is true.

Run the focused checks from the repository root with Python 3.12.

```sh
python -m unittest discover -s tests -p test_advanced_case.py -v
```

[Read the checks](tests/test_advanced_case.py) · [Scope and limitations](measurement.json)

## Why keep two scores?

**Opportunity · 84** measures the brief, budget and client signals. **Personal fit · 88** asks whether I can show relevant work. I can demonstrate reconciliation checks and still need to see the client’s files. The combined score ranks the queue. It gives no probability of winning.

[Inspect the report](examples/fictional-report.json) · [Check the evidence validator](tests/test_model_evaluation_v2.py#L42-L48) · [Follow a decision through history and reset](tests/test_dashboard_demo.py#L40-L55)

## How the workflow runs

<picture>
  <source media="(max-width: 600px)" srcset="assets/flow-phone.png">
  <img src="assets/flow.png" alt="An email becomes a PostgreSQL record. Two scores and Qdrant evidence inform a draft and audit before human review.">
</picture>

The full workflow uses local Qwen first. A configured OpenAI fallback can receive request content on technical failures. Both paths use the same validation rules. [See the routing](assets/diagrams/model-fallback.svg) and [privacy boundaries](docs/SECURITY_AND_PRIVACY.md). A human decides whether to apply. The dashboard never submits a proposal.

**A title containing `$750` once broke a save.** n8n read the amount as a SQL parameter. Splitting the dollar sign from the digits with `CHR(36)` preserved the title. [Reproduce the transformation in the lab](https://raoul.pages.dev/lab) or [read the regression notes](docs/RELIABILITY.md). The production SQL generator is outside this showcase.

## Run locally with PowerShell

From the repository root on Windows with Python 3.12, run the [launcher](tools/run_dashboard_demo.ps1). First use downloads dependencies. Choose **Review job → Human decision controls → Keep reviewing**, then reopen the job to inspect its history.

```powershell
.\tools\run_dashboard_demo.ps1
```

The [demo backend](dashboard/demo_backend.py) uses fictional files and session state. It needs no account, database, API keys or model. The [representative workflows](workflows/README.md) illustrate selected stages of the larger system.

### Test the public code

Use Windows PowerShell, Python 3.12 and Node.js. In a fresh checkout, run the following commands.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r dashboard/requirements.txt -r services/job-reader/requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The seven test files contain 37 tests. The schema rebuild runs only with `BE03_DATABASE_DSN` pointing at an **empty disposable PostgreSQL database** with the `n8n` role and a password. [Database setup](docs/DATABASE_SETUP.md) · [Integration test](tests/test_database_rebuild.py). Model quality requires [separate evaluation](workflows/evaluation/README.md).

[Product tour](docs/PRODUCT_TOUR.md) · [Architecture](docs/ARCHITECTURE.md) · [Evidence checks](docs/SAFETY_AND_EVIDENCE.md) · [Limitations](docs/LIMITATIONS.md) · [Notice](NOTICE.md)
