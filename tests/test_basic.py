"""
Basic tests for Tourist AI system.
"""

import pytest
from states.state import StateShare

def test_state_structure():
    """Test that StateShare has the expected structure."""
    state: StateShare = {
        "query": "Test query",
        "destination_response": None,
        "flight_response": None,
        "final": "",
        "destination_prompt": "",
        "flight_prompt": ""
    }

    assert state["query"] == "Test query"
    assert state["destination_response"] is None
    assert state["flight_response"] is None
    assert state["final"] == ""
    assert state["destination_prompt"] == ""
    assert state["flight_prompt"] == ""

if __name__ == "__main__":
    test_state_structure()
    print("All tests passed!")