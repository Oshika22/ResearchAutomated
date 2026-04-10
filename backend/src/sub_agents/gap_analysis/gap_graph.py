from src.models.state_models import ResearchState, ResearchGapOutput, GapResult, GapResultList, SearchQueryList
from src.services.gap_search_tool import paper_web_search
from langchain_core.output_parsers import PydanticOutputParser
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
import json


model = ChatOpenAI(
    model="arcee-ai/trinity-large-preview:free",
    openai_api_base="https://openrouter.ai/api/v1",
,
)

gap_parser = PydanticOutputParser(pydantic_object=GapResultList)
search_query_parser = PydanticOutputParser(pydantic_object= SearchQueryList)

def research_paper_search_planner(state: ResearchState):
    keywords = state.get("keywords", [])
    tech_stack = state.get("tech_stack", [])
    domain = state["domain"]

    prompt = f"""
You are an academic research paper search planner.

Domain:
{domain}

Tech stack:
{tech_stack}

Core keywords extracted from the user problem:
{keywords}

Rules:
- Generate EXACTLY 3 search queries
- Each query MUST include at least ONE keyword from the keyword list
- Each query MUST reflect a research methodology or model
- Focus on PEER-REVIEWED research papers (2020 onwards)
- Prefer terms like: method, framework, architecture, model
- Avoid survey-only, blog, or tutorial terms
- Keep each query under 12 words
- Do NOT repeat keywords across all queries

{search_query_parser.get_format_instructions()}
"""
    response = model.invoke(prompt)

    parsed = search_query_parser.parse(response.content)
    print("g1")
    return {
        "research_paper_queries": parsed.search_queries
    }

def research_paper_tool_node(state: ResearchState):
    results = []

    for query in state["research_paper_queries"]:
        tool_result = paper_web_search.invoke(query)

        # Only keep successful results
        if isinstance(tool_result, dict) and "error" not in tool_result:
            results.append(tool_result)
    print("g2")
    return {
        "raw_paper_results": results
    }

def paper_summary_node(state: ResearchState):
    prompt = f"""
You are an academic research paper analyzer.

For EACH paper, extract:
- Paper title
- Publication year
- Methodology
- Key results
- Limitations or weaknesses
- Link or DOI

Papers:
{state['raw_paper_results']}

Return a concise structured summary per paper.
"""

    response = model.invoke(prompt)
    print("g3")
    return {
        "paper_summaries": response.content
    }

def research_gap_tool_node(state: ResearchState):
    prompt = f"""
You are a research gap extraction agent.

Domain: {state['domain']}
Tech stack: {state['tech_stack']}

Below are structured summaries of research papers:
{state['paper_summaries']}

Task:
- For EACH paper, extract:
  - name (paper title)
  - year
  - method
  - result
  - ONE clear research gap or limitation
  - link or DOI
- Be precise and academic
- Do NOT invent papers
- Output must strictly follow the schema

{gap_parser.get_format_instructions()}
"""

    response = model.invoke(prompt)
    parsed = gap_parser.parse(response.content)
    print("g4")
    return {
        "research_gaps": parsed.gaps
    }

gapSubGraph = StateGraph(ResearchState)

gapSubGraph.add_node("paper_planner", research_paper_search_planner)
gapSubGraph.add_node("paper_tool", research_paper_tool_node)
gapSubGraph.add_node("gap_tool", research_gap_tool_node)
gapSubGraph.add_node("paper_summary", paper_summary_node)

gapSubGraph.set_entry_point("paper_planner")
gapSubGraph.add_edge("paper_planner", "paper_tool")
gapSubGraph.add_edge("paper_tool", "paper_summary")
gapSubGraph.add_edge("paper_summary", "gap_tool")
gapSubGraph.add_edge("gap_tool", END)
print("gap_worked")
gap_app = gapSubGraph.compile()