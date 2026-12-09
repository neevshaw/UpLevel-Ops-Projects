# Legal Assessment

A legal-operations maturity assessment tool built for UpLevel Ops. An UpLevel admin uploads a client's documents (policies, process docs, slide decks, interview notes); the app extracts pain points, tools, processes, and metrics with an LLM, scores the client against a legal-ops maturity model, and publishes an HTML dashboard with prioritized recommendations that the client can log in to view.

## How it works

The whole app is a single AWS Lambda function running a Flask app through `serverless_wsgi`. Long-running work is done by the function invoking **itself** asynchronously with a `worker` payload, so each stage stays within Lambda's time limit.

1. **Upload** (`POST /Legal_Assessment/pipeline/upload`, admin only): creates or updates the client's login, stores the files in S3 under `<company>/`, and starts the worker.
2. **`file_processing`**: parses PDF, DOCX, PPTX, and TXT files into chunks (`services/parsing.py`), runs LLM extraction on up to 50 chunks (`services/llm.py`), and dedupes/scores the results with an impact x effort heuristic (`services/synthesis.py`).
3. **`score_baseline`**: scores one maturity category per invocation by fuzzy-matching each criterion's level descriptors against the chunks (`services/current_state_baseline.py`), then chains to the next category.
4. **`policy`**: retrieves relevant policy snippets by embedding similarity and asks the LLM for a policy-aligned level per category (`services/policy_adjudicator.py`), generates recommendations (`services/recommendations.py`), and renders the dashboard (`services/dashboard.py`) to `<company>/dashboard.html` in S3.

Clients log in at `/Legal_Assessment/` and are shown their dashboard (or a "coming soon" page while processing runs). User accounts live in MySQL via SQLAlchemy.
