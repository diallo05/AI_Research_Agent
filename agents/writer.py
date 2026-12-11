
from langchain_openai import ChatOpenAI
from llm import llm


def writer_node(state):

    question = state["question"]
    papers = state["papers"]
    analysis = state["analysis"]
    critique = state["critique"]

    references = "\n".join([
        f"- {p['title']} : {p['url']}"
        for p in papers
    ])

    prompt = f"""
    Tu es un rédacteur scientifique expérimenté.

    Rédige un rapport scientifique complet en français.

    QUESTION :
    {question}

    ANALYSE :
    {analysis}

    CRITIQUE ET VALIDATION :
    {critique}

    ARTICLES ET RÉFÉRENCES :
    {references}

    Structure du rapport :

    # Titre

    ## Résumé
    ## Introduction
    ## Contexte scientifique
    ## État de l'art
    ## Analyse comparative
    ## Discussion
    ## Limites
    ## Perspectives de recherche
    ## Conclusion
    ## Références bibliographiques

    Consignes :
    - Utilise un style académique.
    - Assure une bonne cohérence entre les sections.
    - Cite les sources fournies.
    - N'invente pas de références bibliographiques.
    - Distingue les résultats des interprétations.
    """

    response = llm.invoke(prompt)

    return {
        "report": response.content
    }
