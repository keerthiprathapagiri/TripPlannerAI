from langchain_core.messages import HumanMessage, AIMessage
from graph.state import PlannerState
from config.llm import llm
from prompts.itinerary_prompt import itinerary_prompt


def input_city(state: PlannerState) -> PlannerState:
    city = input("Enter the city for your day trip: ")

    return {
        **state,
        "city": city,
        "messages": state["messages"] + [HumanMessage(content=city)]
    }


def input_interest(state: PlannerState) -> PlannerState:
    interests = input(
        f"Enter interests for {state['city']} (comma-separated): "
    )

    interest_list = [i.strip() for i in interests.split(",")]

    return {
        **state,
        "interests": interest_list,
        "messages": state["messages"] + [HumanMessage(content=interests)]
    }


def create_itinerary(state: PlannerState) -> PlannerState:
    print(
        f"\nCreating itinerary for {state['city']} "
        f"based on interests: {', '.join(state['interests'])}"
    )

    response = llm.invoke(
        itinerary_prompt.format_messages(
            city=state["city"],
            interests=", ".join(state["interests"])
        )
    )

    print("\nFinal Itinerary:\n")
    print(response.content)

    return {
        **state,
        "itinerary": response.content,
        "messages": state["messages"] + [AIMessage(content=response.content)]
    }
