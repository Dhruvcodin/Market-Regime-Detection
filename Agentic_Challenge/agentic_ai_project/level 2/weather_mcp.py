import os
from fastmcp import FastMCP


mcp = FastMCP()

@mcp.tool() ## Writting this is important because it will tell the fast MCP framework to register this function as a weather detection tool
def get_weather(city: str):


    ## let us print some mock data

    if city.lower() == "hyderabad":
        return "According to the Weather API,The weather is sunny with a average temperature of 30 degrees celsius"
    elif city.lower() == "london":
        return "According to the Weather API,The Weather is foggy and cold"
    else:
        return "Weather information is not available for this city"


if __name__== "__main__":
    mcp.run()



