<<<<<<< HEAD
# Tourist AI Agent

A multi-agent AI system for travel planning and flight booking using LangChain and LangGraph.

## Features

- **Query Analysis**: Automatically analyzes travel queries and divides them into destination planning and flight booking tasks
- **Destination Planning**: Creates detailed travel itineraries with attractions and dining recommendations
- **Flight Booking**: Searches for flights and opens booking pages on Agoda
- **Multi-agent Architecture**: Uses specialized agents for different aspects of travel planning

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables in `.env`:
   ```
   TAVILY_API_KEY=your_tavily_api_key
   OPENROUTER_API_KEY=your_openrouter_api_key
   x-rapidapi-key=your_rapidapi_key
   ```

## Usage

Run the main script:
```bash
python main.py "I want to travel from Ho Chi Minh City to Hanoi for 3 days from Feb 20-23, 2026, with 4 people including 2 children"
```

Or run interactively:
```bash
python main.py
```

## Project Structure

```
Tourist/
├── agents/          # Agent definitions and logic
├── prompts/         # System prompts for agents
├── states/          # State management and workflow
├── tools/           # External tools (search, flight booking)
├── main.py          # Main entry point
├── requirements.txt # Python dependencies
└── README.md        # This file
```

## Architecture

The system uses a multi-agent architecture with LangGraph:

1. **Analyze Agent**: Parses user queries and creates specific prompts for destination and flight agents
2. **Destination Agent**: Plans travel itineraries using web search
3. **Flight Agent**: Searches for flights and opens booking pages
4. **Final Response**: Combines results into a comprehensive travel plan

## API Keys Required

- **Tavily API**: For web search functionality
- **OpenRouter API**: For LLM access
- **RapidAPI Google Flights**: For flight search

## License

MIT License
=======
# suggest-full-destination
>>>>>>> 7a340b81743c1ebc713a8433bc0b376e6a8ad9f5
