from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Student Risk Scoring API")


class StudentInput(BaseModel):
    gpa: float = Field(ge=0.0, le=4.0)
    attendance_rate: float = Field(ge=0.0, le=1.0)
    missed_assignments: int = Field(ge=0)


class ScoreOutput(BaseModel):
    risk_score: float
    flag_for_review: bool


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/score", response_model=ScoreOutput)
def score_student(payload: StudentInput):
    # Placeholder heuristic; swap in a trained scikit-learn model in Week 2
    risk = round(
        (1.0 - payload.gpa / 4.0) * 0.5
        + (1.0 - payload.attendance_rate) * 0.3
        + min(payload.missed_assignments / 10.0, 1.0) * 0.2,
        3,
    )
    return ScoreOutput(risk_score=risk, flag_for_review=risk >= 0.5)
