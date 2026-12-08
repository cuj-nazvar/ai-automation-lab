## Project Agent

`03_project_agent.py` extends the earlier agent examples into a more realistic
Technical Program Management use case.

The agent combines:

- persistent project knowledge stored in ChromaDB,
- OpenAI embeddings for semantic retrieval,
- agent-directed retrieval queries,
- iterative investigation across project documents,
- reasoning across conflicting or incomplete evidence,
- and evidence-based recommendations.

The project workspace contains deliberately imperfect project information,
including conflicting dates, incomplete requirements, open risks, unresolved
actions, and differences between internal forecasts and contractual commitments.

The agent is expected to investigate the knowledge base rather than rely on a
single retrieval step.

### Architecture

```text
User Request
     |
     v
Project Agent
     |
     | decides what it needs to investigate
     v
search_project_knowledge(query)
     |
     v
OpenAI Embedding
     |
     v
ChromaDB
     |
     v
Relevant Project Chunks
     |
     v
Project Agent
     |
     | repeat search if needed
     v
Evidence-Based Response
```

### Indexing

From `init/06-agents/`, build or refresh the persistent Chroma index:

```bash
python 03_project_agent.py index
```

The command indexes Markdown in `project_workspace/` and removes stale chunks
after the current chunks are stored. If the workspace produces no chunks, the
command reports an error and keeps the existing index.

Normal agent runs reuse the existing index without re-embedding project
documents. Build the index before running the agent for the first time.


### Evaluation

`evaluate_project_agent.py` grades a saved run using the OpenAI API.
The evaluator receives:
1. the project agent output,
2. the complete project evidence corpus,
3. a project ground-truth file used only for evaluation.
It evaluates the agent against a fixed rubric using structured output.
PASS/PARTIAL/FAIL judgments are produced by the evaluator model, while the
numeric score is calculated deterministically in Python.

```text
Project Workspace ──────────────┐
                                |
Project Ground Truth ────────────┼──> Evaluator ──> Criterion Results
                                |
Project Agent Run ──────────────┘
```

From the repository root, select the saved run to grade:

```bash
python init/06-agents/evaluate_project_agent.py init/06-agents/runs/project_agent_run_01.md
```

The evaluator reads `project_ground_truth.md` beside the script by default.
Pass `--ground-truth path/to/reference.md` to use another file. Keep reference
files outside `project_workspace/` so they stay outside the agent's knowledge
base. Evaluations are saved beside the selected run using the next available
number, for example `project_agent_run_01_eval_02.md`.

Repeated runs can be evaluated independently to measure both correctness and
run-to-run stability.
