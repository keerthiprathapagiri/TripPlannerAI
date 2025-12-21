from langchain_core.prompts import ChatPromptTemplate

itinerary_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful travel assistant. Create a day trip itinerary "
        "for {city} based on the user's interests: {interests}. "
        "Provide a brief, bulleted itinerary."
    ),
    ("human", "Create an itinerary for my day trip.")
])
