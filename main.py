
from dotenv import load_dotenv

# Charger les variables du fichier .env
load_dotenv()

# Importer les agents après le chargement
from workflow.graph import app


def run_reacher(question: str):

    initial_state = {
        "question": question,
        "sub_questions": [],
        "papers": [],
        "summaries": [],
        "analysis": "",
        "critique": "",
        "approved": False,
        "iteration": 0,
        "report": ""
    }

    result = app.invoke(initial_state)

    return result


if __name__ == "__main__":

    question = input("Entrez votre question : ")

    result = run_reacher(question)

    print(result["report"])

    with open("reacher_report.md", "w", encoding="utf-8") as file:
        file.write(result["report"])
