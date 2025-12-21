from langchain_core.messages import HumanMessage
from graph.workflow import build_workflow


def travel_planner(user_request: str):
    print(f"Initial Request: {user_request}\n")

    app = build_workflow()

    state = {
        "messages": [HumanMessage(content=user_request)],
        "city": "",
        "interests": [],
        "itinerary": "",
    }

    for _ in app.stream(state):
        pass


if __name__ == "__main__":
    user_request = "I want to plan a day trip"
    travel_planner(user_request)
