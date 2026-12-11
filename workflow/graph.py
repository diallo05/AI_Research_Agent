
from langgraph.graph import StateGraph, START, END

from state import ReacherState

from agents.planner import planner_node
from agents.researcher import researcher_node
from agents.summarizer import summarizer_node
from agents.analyst import analyst_node
from agents.critic import critic_node
from agents.writer import writer_node


MAX_ITERATIONS = 3


# Décision après la critique
def should_continue(state: ReacherState):

    if state["approved"]:
        return "write"

    if state["iteration"] >= MAX_ITERATIONS:
        return "write"

    return "revise"


# Création du graphe
workflow = StateGraph(ReacherState)


# Enregistrement des agents
workflow.add_node("planner", planner_node)
workflow.add_node("researcher", researcher_node)
workflow.add_node("summarizer", summarizer_node)
workflow.add_node("analyst", analyst_node)
workflow.add_node("critic", critic_node)
workflow.add_node("writer", writer_node)


# Connexions principales
workflow.add_edge(START, "planner")

workflow.add_edge("planner", "researcher")

workflow.add_edge("researcher", "summarizer")

workflow.add_edge("summarizer", "analyst")

workflow.add_edge("analyst", "critic")


# Boucle de validation
workflow.add_conditional_edges(
    "critic",
    should_continue,
    {
        "revise": "analyst",
        "write": "writer"
    }
)


# Fin du workflow
workflow.add_edge("writer", END)


# Compilation
app = workflow.compile()
