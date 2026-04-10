import os
from langchain_core.output_parsers import PydanticOutputParser
from langgraph.graph import StateGraph, END
import json
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
# from prompts import DOMAIN_SYSTEM_PROMPT
from src.models.state_models import ResearchState, DOMAIN_TO_TECH, ProblemStruct, ProblemStructList, CodeFile, CodeOutput, ImplementationPlan, MethodologyOutput
from src.sub_agents.dataset_resercher.dataset_graph import dataset_app
from src.sub_agents.gap_analysis.gap_graph import gap_app
from dotenv import load_dotenv

model = ChatOpenAI(
    model="arcee-ai/trinity-large-preview:free",
    openai_api_base="https://openrouter.ai/api/v1",
   
)

DOMAIN_SYSTEM_PROMPT = """
You are an expert research advisor.

Your task is to classify the user's research intent into ONE of the following domains:
- Machine Learning (Tabular)
- Computer Vision
- Natural Language Processing
- Time Series
- Multimodal

Rules:
- Choose exactly ONE domain
- Base your decision on data modality implied by the problem
- Do NOT invent new domain names
- Be conservative and realistic
"""

def domain_detection_node(state: ResearchState) -> dict:
    domain_prompt = PromptTemplate(
    template="""
{system}

User input:
{instruction}

Return your answer in the following format ONLY:

Domain: <one of the allowed domains>
Reason: <one sentence explanation>
keywords: <comma-separated that will help to search datasets and research papers>
""",
    input_variables=["instruction"],
    partial_variables={"system": DOMAIN_SYSTEM_PROMPT}
)
    response = model.invoke(
        domain_prompt.format(
            instruction=state["user_instruction"]
        )
    )

    content = response.content

    # Simple, safe parsing
    lines = [line for line in content.splitlines() if line.strip()]

    domain = lines[0].replace("Domain:", "").strip()
    keywords_line = lines[2].replace("Keywords:", "").strip()

    keywords = [k.strip() for k in keywords_line.split(",") if k.strip()]

    tech_stack = DOMAIN_TO_TECH.get(domain, [])
    print("p1")
    return {
        "domain": domain,
        "tech_stack": tech_stack,
        "keywords": keywords
    }

def dataset_node(state: ResearchState) -> dict:
    if state.get("datasets"):
        return {}

    result = dataset_app.invoke(state)
    print("p2")
    return {
        "search_queries": result.get("search_queries"),
        "raw_dataset_results": result.get("raw_dataset_results"),
        "datasets": result.get("datasets"),
        "filtered_dataset_results": result.get("filtered_dataset_results"),
    }

def gap_node(state: ResearchState) -> dict:
    if state.get("research_gaps"):
        return {}

    result = gap_app.invoke(state)
    print("p3")
    return {
        "research_paper_queries": result.get("research_paper_queries"),
        "raw_paper_results": result.get("raw_paper_results"),
        "research_gaps": result.get("research_gaps"),
    }

problem_parser = PydanticOutputParser(pydantic_object=ProblemStructList)
def ps_suggestion_node(state: ResearchState) -> dict:
    
    datasets = state.get("datasets", [])  # validated DatasetResult objects
    domain = state.get("domain", "the given domain")
    
    prompt = PromptTemplate(
        template="""
You are an academic research assistant.

Domain:
{domain}



Available Datasets (validated):
{datasets}

Task:
Generate 3–5 HIGH-QUALITY research problem statements.

STRICT RULES (MANDATORY):
1. EACH problem MUST use at least ONE dataset
2. A problem MAY use MULTIPLE datasets
3. If existing datasets are insufficient:
   - Propose REAL, well-known datasets
   - Do NOT invent fake sources
4. Every problem MUST be clearly linked to one or more research gaps
5. Dataset fields MUST be fully populated:
   - name
   - task
   - source
   - link
   - Attributes (empty list allowed)
6. Index problems starting from 0
7. Output MUST follow the given JSON schema EXACTLY

{format_instructions}
""",
        input_variables=["domain", "datasets"],
        partial_variables={
            "format_instructions": problem_parser.get_format_instructions()
        }
    )

    response = model.invoke(
        prompt.format(
            domain=domain,
            # research_gaps=research_gaps,
            datasets=datasets  # pass full structured datasets
        )
    )

    parsed = problem_parser.parse(response.content)
    print("p4")
    return {
        "problem_statements": parsed.problems
    }

def problem_selection_node(state: ResearchState) -> dict:
    idx = state.get("selected_problem_index")

    if idx is None:
        raise ValueError("Problem index not provided")

    problems = state["problem_statements"]

    if idx < 0 or idx >= len(problems):
        raise ValueError("Invalid problem index")
    print("p5")
    return {
        "selected_problem": problems[idx]
    }


methodology_parser = PydanticOutputParser(pydantic_object=MethodologyOutput)
def methodology_node(state: ResearchState) -> dict:
    problem: ProblemStruct = state["selected_problem"]

    prompt = PromptTemplate(
        template="""
You are an expert academic researcher and ML engineer.

Domain:
{domain}

Selected Research Problem:
{statement}

Research Gaps Addressed:
{gaps}

Datasets:
{datasets}

Tech Stack:
{tech_stack}

TASK:
Generate a COMPLETE research methodology.

STRICT RULES:
1. Methodology MUST directly address the stated research gaps
2. Use ONLY the provided datasets
3. Be realistic and implementable
4. Include:
   - data preprocessing
   - model selection
   - training strategy
   - evaluation methodology
5. Provide a SHORT but meaningful Python code snippet
6. Output MUST strictly follow the schema

{format_instructions}
""",
        input_variables=[
            "domain",
            "statement",
            "gaps",
            "datasets",
            "tech_stack"
        ],
        partial_variables={
            "format_instructions": methodology_parser.get_format_instructions()
        }
    )

    response = model.invoke(
        prompt.format(
            domain=state["domain"],
            statement=problem.statement,
            gaps=problem.gap,
            datasets=[
                {
                    "name": d.name,
                    "task": d.task,
                    "source": d.source,
                    "link": d.link
                }
                for d in problem.dataset
            ],
            tech_stack=state["tech_stack"]
        )
    )

    parsed = methodology_parser.parse(response.content)
    print("p6")
    return {
        "methodology": parsed
    }

implementation_plan_parser = PydanticOutputParser(pydantic_object=ImplementationPlan)
  
def implementation_planner_node(state: ResearchState) -> dict:
    problem: ProblemStruct = state["selected_problem"]
    methodology: MethodologyOutput = state["methodology"]

    prompt = PromptTemplate(
        template="""
You are an ML system architect.

Research Problem:
{statement}

Datasets:
{datasets}

Methodology:
{methodology}

TASK:
Create an IMPLEMENTATION PLAN.
Do NOT write code.
Be realistic and executable.

{format_instructions}
""",
        input_variables=["statement", "datasets", "methodology"],
        partial_variables={
            "format_instructions": implementation_plan_parser.get_format_instructions()
        }
    )

    response = model.invoke(
        prompt.format(
            statement=problem.statement,
            datasets=[d.name for d in problem.dataset],
            methodology=methodology
        )
    )

    parsed = implementation_plan_parser.parse(response.content)
    print("p8")
    return {
        "implementation_plan": parsed
    }

code_parser = PydanticOutputParser(
    pydantic_object=CodeOutput
)

def code_generation_node(state: ResearchState) -> dict:
    plan: ImplementationPlan = state["implementation_plan"]
    problem: ProblemStruct = state["selected_problem"]

    plan_json = plan.model_dump_json(indent=2)

    prompt = PromptTemplate(
        template="""
You are a senior ML engineer.

Research Problem:
{problem}

Implementation Plan (STRICTLY FOLLOW THIS):
{plan}

FILES TO GENERATE (MANDATORY):
{files}

TASK:
Generate COMPLETE, RUNNABLE Python code.
Rules:
- One file per CodeFile
- Filename MUST exactly match the list above
- No placeholders
- No pseudo-code
- Include comments
- Code must be importable and executable
- Follow ML best practices

If output cannot be completed fully, STOP and do not respond.

{format_instructions}
""",
        input_variables=["problem", "plan", "files"],
        partial_variables={
            "format_instructions": code_parser.get_format_instructions()
        }
    )

    response = model.invoke(
        prompt.format(
            problem=problem.statement,
            plan=plan_json,
            files=", ".join(plan.files)
        )
    )

    parsed: CodeOutput = code_parser.parse(response.content)

    # SAVE FILES TO codefiles/ FOLDER
    base_dir = "codefiles"
    os.makedirs(base_dir, exist_ok=True)

    for file in parsed.files:
        file_path = os.path.join(base_dir, file.filename)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(file.code)
    print("p9")
    return {
        "implementation_code": parsed,
        "codefiles_path": base_dir
    }

def save_code_files_node(state: ResearchState) -> dict:
    code_output: CodeOutput = state["implementation_code"]

    base_dir = "generated_code"
    os.makedirs(base_dir, exist_ok=True)

    for file in code_output.files:
        file_path = os.path.join(base_dir, file.filename)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(file.code)
    print("p10")
    return {
        "saved_path": base_dir
    }

graph = StateGraph(ResearchState)

graph.add_node("domain_detection", domain_detection_node)
graph.add_node("dataset", dataset_node)
graph.add_node("gap", gap_node)
graph.add_node("ps_suggestion", ps_suggestion_node)
graph.add_node("problem_selection", problem_selection_node)
graph.add_node("methodology", methodology_node)
graph.add_node('implementation_planner',implementation_planner_node)
graph.add_node('code_generation', code_generation_node)
# graph.add_node('save_code_files', save_code_files_node)

graph.set_entry_point("domain_detection")
graph.add_edge("domain_detection", "dataset")
# graph.add_edge("domain_detection", "gap")
graph.add_edge("dataset", "ps_suggestion")
# graph.add_edge("gap", "ps_suggestion")
graph.add_edge("ps_suggestion", "problem_selection")
graph.add_edge("problem_selection", "gap")
graph.add_edge("gap", "methodology")
graph.add_edge("methodology", "implementation_planner")
graph.add_edge("implementation_planner", "code_generation")
# graph.add_edge("code_generation", "save_code_files")
graph.add_edge("code_generation", END)
print("master_worked")

app = graph.compile()