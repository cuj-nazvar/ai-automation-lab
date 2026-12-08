import json
import re
import sys
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

EMBEDDING_MODEL = "text-embedding-3-small"

BASE_PATH = Path(__file__).parent
CHROMA_PATH = BASE_PATH / "project_chroma_db"

WORKSPACE_PATH = BASE_PATH / "project_workspace"

AGENT_PROMPT_PATH = BASE_PATH / "prompts" / "project_agent.md"

chroma_client = chromadb.PersistentClient(path=str(CHROMA_PATH))

collection = chroma_client.get_or_create_collection(name="project_knowledge")


def load_documents() -> list[dict]:
    documents = []

    for path in WORKSPACE_PATH.rglob("*.md"):
        documents.append(
            {
                "source": str(path.relative_to(WORKSPACE_PATH)),
                "content": path.read_text(encoding="utf-8"),
            }
        )

    return documents


def load_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def chunk_documents(documents: list[dict]) -> list[dict]:
    chunks = []

    for document in documents:
        sections = re.split(
            r"(?=^#{2,3} )",
            document["content"],
            flags=re.MULTILINE,
        )

        for index, section in enumerate(sections):
            section = section.strip()

            if not section:
                continue

            chunks.append(
                {
                    "source": document["source"],
                    "chunk_id": f"{document['source']}:{index}",
                    "content": section,
                }
            )

    return chunks


def embed_texts(texts: list[str]) -> list[list[float]]:
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=texts,
    )

    return [item.embedding for item in response.data]


def index_project_knowledge() -> None:
    documents = load_documents()
    chunks = chunk_documents(documents)
    if not chunks:
        raise SystemExit(f"No indexable Markdown chunks found in {WORKSPACE_PATH}.")

    chunk_ids = [chunk["chunk_id"] for chunk in chunks]
    print(f"Indexing {len(chunks)} chunks...")

    embeddings = embed_texts([chunk["content"] for chunk in chunks])

    collection.upsert(
        ids=chunk_ids,
        documents=[chunk["content"] for chunk in chunks],
        metadatas=[
            {
                "source": chunk["source"],
            }
            for chunk in chunks
        ],
        embeddings=embeddings,
    )

    stored_ids = collection.get(include=[])["ids"]
    stale_ids = sorted(set(stored_ids).difference(chunk_ids))
    if stale_ids:
        collection.delete(ids=stale_ids)
        print(f"Removed stale chunks: {len(stale_ids)}")

    print(f"Stored chunks: {collection.count()}")


def search_project_knowledge(
    query: str,
    top_k: int = 5,
) -> list[dict]:

    query_embedding = embed_texts([query])[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )

    matches = []

    for i in range(len(results["ids"][0])):
        matches.append(
            {
                "chunk_id": results["ids"][0][i],
                "source": results["metadatas"][0][i]["source"],
                "content": results["documents"][0][i],
                "distance": results["distances"][0][i],
            }
        )

    return matches


TOOLS = [
    {
        "type": "function",
        "name": "search_project_knowledge",
        "description": (
            "Search the project knowledge base for information relevant "
            "to a project question. Use this tool to investigate project "
            "requirements, plans, risks, decisions, actions, customer "
            "discussions, engineering status, dependencies, resources, "
            "commercial commitments, and change requests."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": (
                        "A focused search query describing the project "
                        "information or evidence needed."
                    ),
                },
            },
            "required": ["query"],
            "additionalProperties": False,
        },
    }
]


def execute_tool(name: str, arguments: dict):
    if name == "search_project_knowledge":
        return search_project_knowledge(
            query=arguments["query"],
        )

    raise ValueError(f"Unknown tool: {name}")


agent_prompt = load_text_file(AGENT_PROMPT_PATH)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "index":
        index_project_knowledge()
        return

    if collection.count() == 0:
        raise SystemExit(
            "The project knowledge index is empty. "
            "Run 'python 03_project_agent.py index' from init/06-agents first."
        )

    response = client.responses.create(
        model="gpt-5.5",
        input=agent_prompt,
        tools=TOOLS,
    )

    while True:
        tool_calls = [item for item in response.output if item.type == "function_call"]

        if not tool_calls:
            print("\nFINAL ANSWER\n")
            print(response.output_text)
            break

        tool_outputs = []

        for tool_call in tool_calls:
            arguments = json.loads(tool_call.arguments)

            print("\n" + "=" * 80)
            print(f"TOOL: {tool_call.name}")
            print(f"ARGUMENTS: {arguments}")

            result = execute_tool(
                tool_call.name,
                arguments,
            )

            print(f"RESULT: {result}")

            tool_outputs.append(
                {
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": json.dumps(result),
                }
            )

        response = client.responses.create(
            model="gpt-5.5",
            previous_response_id=response.id,
            input=tool_outputs,
            tools=TOOLS,
        )


if __name__ == "__main__":
    main()
