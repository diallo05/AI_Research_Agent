
from typing import List
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from llm import llm


class PlannerOutput(BaseModel):
    sub_questions: List[str] = Field(
        description="Liste des sous-questions de recherche"
    )


planner_llm = llm.with_structured_output(PlannerOutput)


def planner_node(state):

    question = state["question"]

    prompt = f"""
    Tu es un expert en méthodologie de recherche scientifique.

    Décompose la question suivante en 4 à 6 sous-questions
    précises, complémentaires et pertinentes.

    Question principale :
    {question}

    Les sous-questions doivent permettre une recherche
    scientifique approfondie.
    """

    result = planner_llm.invoke(prompt)

    return {
        "sub_questions": result.sub_questions
    }
