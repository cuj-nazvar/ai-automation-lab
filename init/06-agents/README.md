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

### Indexing

Project documents are stored under:
project_workspace/

Build or rebuild the persistent Chroma index with:
python 03_project_agent.py index

Normal agent runs reuse the existing index and do not re-embed the project
documents.

### Evaluation

evaluate_project_agent.py provides a separate offline evaluation harness.
The evaluator receives:
1. the project agent output,
2. the complete project evidence corpus,
3. a hidden project ground-truth file used only for evaluation.
It evaluates the agent against a fixed rubric using structured output.
PASS/PARTIAL/FAIL judgments are produced by the evaluator model, while the
numeric score is calculated deterministically in Python.

Project Workspace ──────────────┐
                                |
Hidden Ground Truth ────────────┼──> Evaluator ──> Criterion Results
                                |
Project Agent Run ──────────────┘

The ground-truth file is intentionally excluded from the project agent's
knowledge base.
Repeated runs can be evaluated independently to measure both correctness and
run-to-run stability.