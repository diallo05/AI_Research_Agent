
from pydantic import BaseModel, Field
from llm import llm


class CriticOutput(BaseModel):
    approved: bool = Field(
        description="True si l'analyse est satisfaisante"
    )

    critique: str = Field(
        description="Critique détaillée et améliorations nécessaires"
    )



critic_llm = llm.with_structured_output(CriticOutput)


def critic_node(state):

    question = state["question"]
    analysis = state["analysis"]
    summaries = state["summaries"]

    prompt = f"""
    Tu es un évaluateur scientifique indépendant.

    Question :
    {question}

    Résumés des articles :
    {summaries}

    Analyse à évaluer :
    {analysis}

    Évalue cette analyse selon les critères suivants :

    1. Cohérence scientifique
    2. Profondeur de l'analyse
    3. Pertinence des arguments
    4. Couverture de la question
    5. Identification des limites
    6. Absence d'affirmations non justifiées

    Si l'analyse présente des lacunes importantes,
    approved doit être False.

    Sinon, approved doit être True.

    Fournis des recommandations précises et exploitables.
    """

    result = critic_llm.invoke(prompt)

    return {
        "approved": result.approved,
        "critique": result.critique,
        "iteration": state.get("iteration", 0) + 1
    }
