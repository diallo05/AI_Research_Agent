
from agents.planner import PlannerOutput
from llm import llm



def summarizer_node(state):

    papers = state["papers"]

    summaries = []

    for paper in papers:

        prompt = f"""
        Tu es un expert en analyse de publications scientifiques.

        Résume l'article suivant :

        Titre : {paper['title']}

        Contenu :
        {paper['content']}

        Produis un résumé contenant :

        1. Objectif de l'étude
        2. Méthodologie
        3. Résultats principaux
        4. Contributions scientifiques
        5. Limites de l'étude

        N'invente aucune information absente de la source.
        """

        response = llm.invoke(prompt)

        summary = f"""
        Article : {paper['title']}
        URL : {paper['url']}

        {response.content}
        """

        summaries.append(summary)

    return {
        "summaries": summaries
    }
