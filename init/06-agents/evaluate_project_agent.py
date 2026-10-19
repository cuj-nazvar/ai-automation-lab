import json
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

BASE_PATH = Path(__file__).parent

GROUND_TRUTH_PATH = BASE_PATH / "project_ground_truth.md"
WORKSPACE_PATH = BASE_PATH / "project_workspace"
RUN_PATH = BASE_PATH / "runs" / "project_agent_run_03.md"

EVALUATOR_PROMPT_PATH = BASE_PATH / "prompts" / "project_agent_evaluator.md"

SCORE_VALUES = {
    "PASS": 1.0,
    "PARTIAL": 0.5,
    "FAIL": 0.0,
}


def load_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_project_evidence(workspace_path: Path) -> str:
    evidence = []

    for path in sorted(workspace_path.rglob("*.md")):
        relative_path = path.relative_to(workspace_path)
        content = path.read_text(encoding="utf-8")

        evidence.append(f"# SOURCE: {relative_path}\n\n{content}")

    return "\n\n---\n\n".join(evidence)


def calculate_score(evaluation_data: dict) -> dict:
    criteria = evaluation_data["criteria"]

    earned_points = sum(SCORE_VALUES[item["result"]] for item in criteria)

    max_points = len(criteria)

    percentage = earned_points / max_points * 100 if max_points > 0 else 0.0

    return {
        "earned_points": earned_points,
        "max_points": max_points,
        "percentage": round(percentage, 1),
    }


evaluator_prompt = load_text_file(EVALUATOR_PROMPT_PATH)
ground_truth = load_text_file(GROUND_TRUTH_PATH)
agent_run = load_text_file(RUN_PATH)

EVALUATION_SCHEMA = {
    "type": "object",
    "properties": {
        "criteria": {
            "type": "array",
            "minItems": 12,
            "maxItems": 12,
            "items": {
                "type": "object",
                "properties": {
                    "criterion": {
                        "type": "string",
                    },
                    "result": {
                        "type": "string",
                        "enum": ["PASS", "PARTIAL", "FAIL"],
                    },
                    "reason": {
                        "type": "string",
                    },
                    "agent_evidence": {
                        "type": "string",
                    },
                },
                "required": [
                    "criterion",
                    "result",
                    "reason",
                    "agent_evidence",
                ],
                "additionalProperties": False,
            },
        },
        "unsupported_claims": {
            "type": "array",
            "items": {
                "type": "string",
            },
        },
        "overall_assessment": {
            "type": "string",
        },
    },
    "required": [
        "criteria",
        "unsupported_claims",
        "overall_assessment",
    ],
    "additionalProperties": False,
}


def create_evaluation_output_path(run_path: Path) -> Path:
    run_directory = run_path.parent
    run_name = run_path.stem

    eval_number = 1

    while True:
        eval_path = run_directory / f"{run_name}_eval_{eval_number:02d}.md"

        if not eval_path.exists():
            return eval_path

        eval_number += 1


def evaluate_agent(
    ground_truth: str,
    project_evidence: str,
    agent_run: str,
) -> str:

    evaluator_prompt = load_text_file(EVALUATOR_PROMPT_PATH)

    evaluation_input = f"""
# PROJECT GROUND TRUTH

{ground_truth}


# PROJECT EVIDENCE

{project_evidence}


# PROJECT AGENT OUTPUT

{agent_run}
"""

    response = client.responses.create(
        model="gpt-5.5",
        instructions=evaluator_prompt,
        input=evaluation_input,
        text={
            "format": {
                "type": "json_schema",
                "name": "project_agent_evaluation",
                "strict": True,
                "schema": EVALUATION_SCHEMA,
            }
        },
    )

    return response.output_text


def main():
    ground_truth = load_text_file(GROUND_TRUTH_PATH)
    project_evidence = load_project_evidence(WORKSPACE_PATH)
    agent_run = load_text_file(RUN_PATH)

    evaluation = evaluate_agent(
        ground_truth,
        project_evidence,
        agent_run,
    )

    evaluation_data = json.loads(evaluation)

    score = calculate_score(evaluation_data)
    evaluation_data["score"] = score

    formatted_evaluation = json.dumps(
        evaluation_data,
        indent=2,
        ensure_ascii=False,
    )

    print(formatted_evaluation)

    evaluation_output_path = create_evaluation_output_path(RUN_PATH)

    evaluation_output_path.write_text(
        f"# Project Agent Evaluation\n\n```json\n{formatted_evaluation}\n```\n",
        encoding="utf-8",
    )

    print(f"\nEvaluation saved to: {evaluation_output_path.name}")


if __name__ == "__main__":
    main()
