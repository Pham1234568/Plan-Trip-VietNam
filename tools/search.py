from langchain.tools import tool
import os
import getpass
import webbrowser
from urllib.parse import urlencode
from tavily import TavilyClient
from dotenv import load_dotenv
import requests
from typing import List, Dict
from langchain_tavily import TavilySearch
load_dotenv()
if not os.environ.get("TAVILY_API_KEY"):
    os.environ["TAVILY_API_KEY"] = getpass.getpass("Tavily API key:\n")

tavily_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

tavily_search_tool = TavilySearch(
    max_results=5,
    topic="general",
)

@tool
def search_web(query: str) -> dict:
    """
    Search engine to look up attractive tourist places

    Args:
        query: Search term, remember relating to places that people come
        
    """
    response = tavily_client.search(
       query=query
    )
    return response

@tool
def open_agoda_flight(
    from_airport: str,
    to_airport: str,
    depart_date: str,
    return_date: str | None = None,
    adults: int = 1,
    cabin: str = "Economy",
) -> str:
    """
    Open Agoda flight page with pre-filled flight information for people to book flight.

    Args:
        from_airport: IATA code of departure airport (e.g. "HAN")
        to_airport: IATA code of arrival airport (e.g. "DAD")
        depart_date: Departure date in YYYY-MM-DD format
        return_date: Return date in YYYY-MM-DD format (optional)
        adults: Number of adult passengers
        cabin: Cabin class (Economy, Business, etc.)
    """
    params = {
        "departureFrom": from_airport,
        "departureFromType": 1,
        "arrivalTo": to_airport,
        "arrivalToType": 1,
        "departDate": depart_date,
        "searchType": 2 if return_date else 1,
        "cabinType": cabin,
        "adults": adults,
    }

    if return_date:
        params["returnDate"] = return_date

    url = "https://www.agoda.com/vi-vn/flights/results?" + urlencode(params)
    webbrowser.open(url)

    return f"Opened Agoda flight search: {url}"

@tool
def search_flights_booking(
    from_airport: str,
    to_airport: str,
    depart_date: str,
    return_date: str | None = None,
    adults: int = 1,
    cabin_class: str = "ECONOMY",
    currency: str = "VND",
) -> List[Dict]:
    """
    Search suitable flights based on information from people.
    Use it when looking up for information about flight itenerary.

    Args:
        from_airport: Departure airport IATA code (e.g. "DAD")
        to_airport: Arrival airport IATA code (e.g. "HAN")
        depart_date: Departure date (YYYY-MM-DD)
        return_date: Return date (YYYY-MM-DD), optional
        adults: Number of adult passengers
        cabin_class: ECONOMY | BUSINESS | FIRST
        currency: Currency code (default: VND)
    """

    url = "https://google-flights2.p.rapidapi.com/api/v1/searchFlights"

    querystring = {
        "departure_id": from_airport,
        "arrival_id": to_airport,
        "outbound_date": depart_date,
        "adults": str(adults),
        "travel_class": cabin_class,
        "currency": "VND",
        "language_code": "vi",
        "country_code": "VN",
        "search_type": "best"
    }

    if return_date:
        querystring["return_date"] = return_date

    headers = {
        "x-rapidapi-key": os.environ["x-rapidapi-key"],
        "x-rapidapi-host": "google-flights2.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers, params=querystring)
    response.raise_for_status()

    content = response.json()
    top_flights = content["data"]["itineraries"]["topFlights"]

    result = []

    for item in top_flights:
        flight = item["flights"][0]

        result.append({
            "departure_time": item["departure_time"],
            "arrival_time": item["arrival_time"],
            "duration": item["duration"]["text"],
            "price": item["price"],
            "airline": flight["airline"],
            "flight_number": flight["flight_number"],
            "from": flight["departure_airport"]["airport_code"],
            "to": flight["arrival_airport"]["airport_code"]
        })
    return result

