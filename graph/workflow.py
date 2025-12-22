from langgraph.graph import StateGraph, END
from graph.state import PlannerState
from graph.nodes import create_itinerary


def build_workflow():
    workflow = StateGraph(PlannerState)

    workflow.add_node("create_itinerary", create_itinerary)
    workflow.set_entry_point("create_itinerary")
    workflow.add_edge("create_itinerary", END)

    return workflow.compile()
