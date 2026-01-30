"""
Tourist AI Agent - Main Entry Point
A multi-agent system for travel planning and flight booking.
"""

import sys
from states.state import app

def main():
    """Main function to run the Tourist AI agent."""
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        query = input("Enter your travel query: ")

    initial_state = {
        "query": query,
        "destination_response": None,
        "flight_response": None,
        "final": "",
        "destination_prompt": "",
        "flight_prompt": ""
    }

    # Run with a thread_id for persistence
    config = {"configurable": {"thread_id": "1"}}
    result = app.invoke(initial_state, config)

    print("\n" + "="*50)
    print("FINAL RESPONSE:")
    print("="*50)
    print(result["final"]["messages"][-1]["content"])

if __name__ == "__main__":
    main()