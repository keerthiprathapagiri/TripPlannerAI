from langgraph.graph import StateGraph, END
from graph.state import PlannerState
from graph.nodes import input_city, input_interest, create_itinerary


def build_workflow():
    workflow = StateGraph(PlannerState)

    workflow.add_node("input_city", input_city)
    workflow.add_node("input_interest", input_interest)
    workflow.add_node("create_itinerary", create_itinerary)

    workflow.set_entry_point("input_city")

    workflow.add_edge("input_city", "input_interest")
    workflow.add_edge("input_interest", "create_itinerary")
    workflow.add_edge("create_itinerary", END)

    return workflow.compile()
