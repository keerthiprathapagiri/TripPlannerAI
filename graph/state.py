from typing import TypedDict, Annotated, List
from langchain_core.messages import HumanMessage, AIMessage

class PlannerState(TypedDict):
    messages: Annotated[
        List[HumanMessage | AIMessage],
        "Conversation history"
    ]
    city: str
    interests: List[str]
    itinerary: str
