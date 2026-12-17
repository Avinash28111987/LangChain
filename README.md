# LangChain Week 2 Day 3: LangSmith tracing

The assignment app is [`traced_app.py`](traced_app.py). It sends three different
prompts through `ChatOpenAI` in one execution and prints each answer. The app
does not call LangSmith APIs or add tracing decorators; LangSmith tracing is
enabled through environment variables before launch.

## Install

From this folder, create and activate a virtual environment, then install the
dependencies used by the repository:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Configure keys

Set these in the shell that will run the app. Keep both keys private and do not
commit them.

macOS/Linux:

```bash
export OPENAI_API_KEY="your-openai-key"
export LANGSMITH_TRACING="true"
export LANGSMITH_API_KEY="your-langsmith-key"
export LANGSMITH_PROJECT="caie-week2"
```

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your-openai-key"
$env:LANGSMITH_TRACING="true"
$env:LANGSMITH_API_KEY="your-langsmith-key"
$env:LANGSMITH_PROJECT="caie-week2"
```

The repository's `.env.example` lists the same variable names. Copy its
template values into your shell or a private local environment file; the app
does not load `.env` files itself.

## Run and inspect

```bash
python traced_app.py
```

The app checks the required environment settings before making model calls.
Then open the `caie-week2` project in LangSmith and confirm all three runs are
listed. Open one run to inspect its exact prompt, response, latency, and token
counts. Those dashboard details and screenshots require your own API keys and
LangSmith account; they are not included in this repository.

The `07_LangSmith.ipynb` notebook is a separate tutorial. Its sample trace and
project name are not evidence that this three-prompt assignment app has been
run in your LangSmith workspace.
