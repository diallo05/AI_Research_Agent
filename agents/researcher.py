
from langchain_tavily import TavilySearch


search_tool = TavilySearch(
    max_results=5,
    topic="general"
)


def researcher_node(state):

    sub_questions = state["sub_questions"]

    all_papers = []

    print("\n[RESEARCHER] Starting research...")

    for question in sub_questions:

        print(f"\nSearching: {question}")

        query = (
            question
            + " scientific research papers studies"
        )

        response = search_tool.invoke({
            "query": query
        })

        # Extraction des résultats Tavily
        if isinstance(response, dict):
            results = response.get("results", [])
        elif isinstance(response, list):
            results = response
        else:
            results = []

        # Vérification des résultats
        for paper in results:

            # Ignorer les éléments non structurés
            if not isinstance(paper, dict):
                continue

            all_papers.append({
                "title": paper.get("title", ""),
                "url": paper.get("url", ""),
                "content": paper.get("content", ""),
                "query": question
            })

    # Suppression des doublons
    unique_papers = {}

    for paper in all_papers:

        url = paper.get("url", "")

        if url:
            unique_papers[url] = paper

    final_papers = list(unique_papers.values())

    print(f"\n[RESEARCHER] {len(final_papers)} papers collected.")

    return {
        "papers": final_papers
    }
