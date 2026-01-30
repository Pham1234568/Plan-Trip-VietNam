from tools import search_web,open_agoda_flight,search_flights_booking,tavily_search_tool
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
from typing_extensions import TypedDict
from prompts import analyze_prompt,destination_prompt,flight_booking_prompt
load_dotenv()

model = ChatOpenAI(
    model="tngtech/tng-r1t-chimera:free",  
    api_key= os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)
class DeterminePrompt(TypedDict):
    """prompt for places and for flight"""
    destination_prompt: str
    flight_prompt: str

agent_analyze=create_agent(model,system_prompt=analyze_prompt,response_format=DeterminePrompt)
agent_destination=create_agent(model,system_prompt=destination_prompt,tools=[tavily_search_tool])
agent_flight=create_agent(model,system_prompt=flight_booking_prompt,tools=[search_flights_booking])
agent_combine=create_agent(model,system_prompt="You are final agent to combine all information")

model_destination=model.bind_tools([open_agoda_flight,search_flights_booking],strict=True)
model_analyze=model.with_structured_output(DeterminePrompt)

