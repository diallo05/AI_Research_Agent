
from typing import TypedDict, List, Dict, Any


class ReacherState(TypedDict, total=False):
    # Question initiale
    question: str

    # Planner
    sub_questions: List[str]

    # Researcher
    papers: List[Dict[str, Any]]

    # Summarizer
    summaries: List[str]

    # Analyst
    analysis: str

    # Critic
    critique: str
    approved: bool
    iteration: int

    # Writer
    report: str
