

from llm import llm


def analyst_node(state):

    question = state["question"]
    summaries = state["summaries"]
    previous_critique = state.get("critique", "")

    prompt = f"""
    Tu es un chercheur scientifique expérimenté.

    Question principale :
    {question}

    Résumés des articles :
    {summaries}

    Critique précédente :
    {previous_critique}

    Réalise une analyse scientifique approfondie.

    Structure ton analyse en :

    1. Introduction
    2. État de l'art
    3. Comparaison des travaux existants
    4. Résultats et tendances communes
    5. Divergences entre les études
    6. Limites des recherches existantes
    7. Lacunes scientifiques
    8. Perspectives de recherche

    Si une critique précédente existe, améliore
    explicitement les points concernés.

    Appuie tes affirmations sur les articles fournis.
    N'invente aucune référence ni aucun résultat.
    """

    response = llm.invoke(prompt)

    return {
        "analysis": response.content
    }
