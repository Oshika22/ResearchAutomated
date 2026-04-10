from typing import List, Dict, Optional, TypedDict, Annotated
import operator
from pydantic import BaseModel, Field
from langgraph.graph import add_messages


# Basic Domain Setup
ALLOWED_DOMAINS = [
    "Machine Learning (Tabular)",
    "Computer Vision",
    "Natural Language Processing",
    "Time Series",
    "Multimodal"
]

DOMAIN_TO_TECH = {
    "Machine Learning (Tabular)": [
        "Python", "Pandas", "NumPy", "Scikit-learn", "XGBoost"
    ],
    "Computer Vision": [
        "Python", "OpenCV", "PyTorch", "Torchvision"
    ],
    "Natural Language Processing": [
        "Python", "HuggingFace Transformers", "spaCy", "NLTK"
    ],
    "Time Series": [
        "Python", "statsmodels", "Prophet", "Scikit-learn"
    ],
    "Multimodal": [
        "Python", "PyTorch", "Transformers", "OpenCV"
    ]
}

# Dataset
class SearchQueryList(BaseModel):
    search_queries: List[str] = Field(
        description="List of search queries for discovering ML datasets",
        min_items=3,
        max_items=3
    )
    

class DatasetResult(BaseModel):
    name: str = Field(description="Official name of the dataset")
    task: str = Field(description="ML task the dataset supports")
    source: str = Field(description="Platform hosting the dataset (Kaggle, UCI, etc.)")
    link: str = Field(description="Direct URL to the dataset")
    Attributes: list = Field(description="Attributs / columns of the dataset")

class DatasetResultList(BaseModel):
    datasets: List[DatasetResult]

# Gap Analysis

class ResearchGapOutput(BaseModel):
    search_queries: List[str] = Field(
        description="Exactly 3 specific, actionable research gaps",
        min_items=3,
        max_items=3
    )
    
class GapResult(BaseModel):
    name: str = Field(description="Title of the research paper")
    year: str = Field(description="Year of publication")
    method: str = Field(description="Methodology or approach used")
    result: str = Field(description="Key findings or results")
    gap: str = Field(description="Identified research gap or limitation")
    link: str = Field(description="Direct URL or DOI of the paper")

class GapResultList(BaseModel):
    gaps: List[GapResult]

# Problem Statement
class ProblemStruct(BaseModel):
    idx: int = Field(description= "index of the problem statement")
    statement: str = Field(description= "define the problem statement")
    dataset: list[DatasetResult] = Field(description= "datset or list of dataset used in that")
    gap: list[str] = Field(description= "research gap for this prob")
class ProblemStructList(BaseModel):
    problems: List[ProblemStruct]

# methodology
class MethodologyOutput(BaseModel):
    objective: str = Field(description="Clear objective of the methodology")
    datasets_used: List[str] = Field(description="Names of datasets used")
    steps: List[str] = Field(description="Step-by-step methodology")
    model_architecture: str = Field(description="Model / algorithm architecture description")
    evaluation_metrics: List[str] = Field(description="Metrics used for evaluation")
    implementation_notes: List[str] = Field(description="Key implementation details or best practices")
    code_snippet: str = Field(description="Minimal Python code or pseudocode illustrating the core method")

# Code Generator
class ImplementationPlan(BaseModel):
    language: str = Field(description="Programming language")
    framework: List[str] = Field(description="Libraries and frameworks to be used")
    files: List[str] = Field(description="List of code files to be created")
    pipeline_steps: List[str] = Field(description="Step-by-step ML pipeline")
    assumptions: List[str] = Field(description="Assumptions made during implementation")

class CodeFile(BaseModel):
    filename: str
    description: str
    imports: List[str] = []
    code: str


class CodeOutput(BaseModel):
    files: List[CodeFile]

# Main State
class ResearchState(TypedDict, total=False):
    user_instruction: str
    domain: str
    tech_stack: List[str]
    keywords: List[str]

    search_queries: List[str]
    raw_dataset_results: List[str]
    datasets: List[DatasetResult] 
    filtered_dataset_results: List[dict]

    research_paper_queries: List[str]
    raw_paper_results: List[dict]
    paper_summaries: str
    research_gaps: List[GapResult]
    
    problem_statements: List[ProblemStruct]
    selected_problem_index: int
    selected_problem: ProblemStruct

    methodology: MethodologyOutput
    implementation_plan: ImplementationPlan
    implementation_code: CodeOutput
    codefiles_path: str



