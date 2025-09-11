# Part 1: This is our "weather tool."
def get_weather(city: str) -> str:
    """
    Returns a simple weather report for a given city.
    This acts as our "tool."
    """
    # We use a simple if-else to provide different weather reports.
    if city.lower() == "hyderabad":
        return "The weather is sunny with an average temperature of 30°C."
    elif city.lower() == "london":
        return "The weather is foggy and cold."
    else:
        return "Sorry, I don't have weather information for that city."

# ---------------------------------------------------------------------

# Part 2: This is our "client agent" that uses the tool.
def ask_agent(question: str) -> str:
    """
    Acts like an agent that can answer questions using a tool.
    """
    # A simple way to check if the question is about weather.
    if "weather" in question.lower() or "raining" in question.lower():
        # The agent extracts the city from the question.
        if "hyderabad" in question.lower():
            city = "hyderabad"
        elif "london" in question.lower():
            city = "london"
        else:
            return "Agent: I can't find a city in your question."
            
        # The agent then calls the "tool" (our function) with the city.
        weather_report = get_weather(city)
        return f"Agent says: {weather_report}"
    else:
        return "Agent says: I can only answer weather-related questions."

# ---------------------------------------------------------------------

# Part 3: We run the code to get an answer.
if __name__ == "__main__":
    # Ask the agent a question.
    my_question = "Is it raining in Hyderabad today?"
    
    # Get the answer from the agent.
    answer = ask_agent(my_question)
    
    # Print the final result.
    print(answer)