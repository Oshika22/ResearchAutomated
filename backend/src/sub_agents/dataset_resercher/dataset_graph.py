from src.models.state_models import ResearchState, DatasetResultList, DatasetResult, SearchQueryList
from src.services.dataset_search_tool import dataset_web_search
from langchain_core.output_parsers import PydanticOutputParser
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
import json


model = ChatOpenAI(
    model="arcee-ai/trinity-large-preview:free",
    openai_api_base="https://openrouter.ai/api/v1",
   
)


dataset_parser = PydanticOutputParser(pydantic_object=DatasetResultList)
search_query_parser = PydanticOutputParser(pydantic_object=SearchQueryList)


def dataset_search_planner(state: ResearchState):
    """
    Plan high-quality dataset search queries using domain-specific keywords.
    """

    domain = state.get("domain", "")
    tech_stack = state.get("tech_stack", [])
    keywords = state.get("keywords", [])

    prompt = f"""
You are a dataset search planner for an academic research assistant.

Context:
- Research domain: {domain}
- Tech stack: {tech_stack}
- Important keywords: {keywords}

Goal:
Generate search queries that help discover REAL machine learning datasets.

Rules:
- Generate EXACTLY 3 search queries
- Each query MUST explicitly indicate dataset intent
  (use words like: dataset, benchmark, open data, corpus)
- Each query must be relevant to the research domain
- Keep each query under 12 words
- Do NOT include tutorials, blogs, reviews, or surveys
- Avoid generic terms like "overview", "introduction", "guide"

Output format:
{search_query_parser.get_format_instructions()}
"""

    response = model.invoke(prompt)

    parsed = search_query_parser.parse(response.content)

    print("g1")
    return {
        "search_queries": parsed.search_queries
    }

def dataset_tool_node(state: ResearchState):
    results = []

    for query in state["search_queries"]:
        tool_result = dataset_web_search.invoke(query)

        # Only keep successful results
        if isinstance(tool_result, dict) and "error" not in tool_result:
            results.append(tool_result)
    print("g2")
    return {
        "raw_dataset_results": results
    }

DATASET_SIGNAL_KEYWORDS = [
    "dataset", "data set", "csv", "download",
    "records", "observations", "samples",
    "time series", "measurements"
]


def has_dataset_signal(text: str) -> bool:
    text = text.lower()
    return any(k in text for k in DATASET_SIGNAL_KEYWORDS)


def dataset_filter_node(state: ResearchState) -> dict:
    filtered_results = []

    for search_block in state.get("raw_dataset_results", []):
        query = search_block.get("query", "")
        clean_results = []

        for r in search_block.get("results", []):
            url = r.get("url", "")
            title = r.get("title", "")
            content = r.get("content", "")

            if not url:
                continue

            # Avoid obvious non-dataset pages
            if any(x in url.lower() for x in ["/blog", "/discussion", ".pdf"]):
                continue

            # Must indicate dataset intent
            if not has_dataset_signal(f"{title} {content}"):
                continue

            clean_results.append({
                "url": url,
                "title": title,
                "content": content
            })

        if clean_results:
            filtered_results.append({
                "query": query,
                "results": clean_results
            })
    print("g3")
    return {
        "filtered_dataset_results": filtered_results
    }

def dataset_validation_node(state: ResearchState) -> dict:
    if not state.get("filtered_dataset_results"):
        return {"datasets": []}

    prompt = f"""
You are an academic dataset extraction agent.

Task:
Extract ONLY real machine learning datasets from the provided web results
and convert them into structured DatasetResult objects.

STRICT RULES:
- Output MUST follow the exact JSON schema provided
- Do NOT invent dataset names
- Do NOT hallucinate attributes
- Use ONLY the provided URLs
- Each dataset must be unique
- If attributes are not mentioned, return an empty list []
- Task must be inferred correctly (e.g., classification, forecasting, prediction)

Field mapping rules:
- name → official dataset name from title or page
- task → ML task supported by dataset
- source → infer from URL (Kaggle, UCI, HuggingFace, data.gov, etc.)
- link → direct dataset URL
- Attributes → dataset columns if mentioned, else []

Output format:
{dataset_parser.get_format_instructions()}

Filtered web search results:
{json.dumps(state["filtered_dataset_results"], indent=2)}
"""

    response = model.invoke(prompt)

    parsed = dataset_parser.parse(response.content)
    print("g4")
    return {
        "datasets": parsed.datasets
    }


datasetSubGraph = StateGraph(ResearchState)

datasetSubGraph.add_node("dataset_planner", dataset_search_planner)
datasetSubGraph.add_node("dataset_tool", dataset_tool_node)
datasetSubGraph.add_node("dataset_validation", dataset_validation_node)
datasetSubGraph.add_node("dataset_filter", dataset_filter_node)

datasetSubGraph.set_entry_point("dataset_planner")
datasetSubGraph.add_edge("dataset_planner", "dataset_tool")
datasetSubGraph.add_edge("dataset_tool", "dataset_filter")
datasetSubGraph.add_edge("dataset_filter", "dataset_validation")
datasetSubGraph.add_edge("dataset_validation", END)
print("datset_worked")
dataset_app = datasetSubGraph.compile()
