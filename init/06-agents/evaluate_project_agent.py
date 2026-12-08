import argparse
import json
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

BASE_PATH = Path(__file__).parent

GROUND_TRUTH_PATH = BASE_PATH / "project_ground_truth.md"
WORKSPACE_PATH = BASE_PATH / "project_workspace"

EVALUATOR_PROMPT_PATH = BASE_PATH / "prompts" / "project_agent_evaluator.md"

SCORE_VALUES = {
    "PASS": 1.0,
    "PARTIAL": 0.5,
    "FAIL": 0.0,
}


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
    client: OpenAI,
    ground_truth: str,
    project_evidence: str,
    agent_run: str,
) -> str:

    evaluator_prompt = load_text_file(EVALUATOR_PROMPT_PATH)

    # Keep the submission and reference material separate from the rubric instructions.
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


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate a saved project agent run.")
    parser.add_argument("run", type=Path, help="Path to the saved run Markdown file.")
    parser.add_argument(
        "--ground-truth",
        type=Path,
        default=GROUND_TRUTH_PATH,
        help="Path to the ground-truth Markdown file (default: %(default)s).",
    )
    args = parser.parse_args()

    try:
        agent_run = load_text_file(args.run)
    except (OSError, UnicodeError) as error:
        parser.error(f"Cannot read run file {args.run}: {error}")

    try:
        ground_truth = load_text_file(args.ground_truth)
    except (OSError, UnicodeError) as error:
        parser.error(f"Cannot read ground-truth file {args.ground_truth}: {error}")

    project_evidence = load_project_evidence(WORKSPACE_PATH)
    load_dotenv()

    evaluation = evaluate_agent(
        OpenAI(),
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

    evaluation_output_path = create_evaluation_output_path(args.run)

    evaluation_output_path.write_text(
        f"# Project Agent Evaluation\n\n```json\n{formatted_evaluation}\n```\n",
        encoding="utf-8",
    )

    print(f"\nEvaluation saved to: {evaluation_output_path.name}")


if __name__ == "__main__":
    main()
