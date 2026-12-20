AGENT_MODEL = "junkie-ref-rules-v1"
SCHEMA = ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]
STEPS = (
    "build_parse_prompt", "parse_query", "search_documents.rank", "search_documents",
    "build_answer_prompt", "compose_answer",
)
TYPES = dict(zip(STEPS, ("prompt", "model", "retrieval", "tool", "prompt", "model")))
GENERATIONS = {"parse_query", "compose_answer"}
TOOL_STEPS = {"search_documents", "search_documents.rank"}
