"""
Prompts package for Tourist AI system.
Contains system prompts for different agents.
"""

from .prompt import analyze_prompt, destination_prompt, flight_booking_prompt, get_final_response

__all__ = ["analyze_prompt", "destination_prompt", "flight_booking_prompt", "get_final_response"]