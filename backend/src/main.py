from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware
from src.master_agent import app as research_app

app = FastAPI(title="Research Automation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for testing (later restrict this)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------- Request Schema -----------
class ResearchRequest(BaseModel):
    user_instruction: str
    selected_problem_index: Optional[int] = None


# ----------- Health Check -----------
@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}


# ----------- Run Full Pipeline -----------
@app.post("/run")
def run_pipeline(request: ResearchRequest):
    try:
        state = {
            "user_instruction": request.user_instruction
        }

        # Step 1: Run until problem statements
        result = research_app.invoke(state)

        return {
            "status": "success",
            "data": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ----------- Select Problem + Continue -----------
# @app.post("/select-problem")
# def select_problem(request: ResearchRequest):
#     try:
#         if request.selected_problem_index is None:
#             raise HTTPException(
#                 status_code=400,
#                 detail="selected_problem_index is required"
#             )

#         state = {
#             "user_instruction": request.user_instruction,
#             "selected_problem_index": request.selected_problem_index
#         }

#         result = research_app.invoke(state)

#         return {
#             "status": "success",
#             "data": result
#         }

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
