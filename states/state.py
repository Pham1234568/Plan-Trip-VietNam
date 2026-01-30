from langchain.messages import AnyMessage
from typing_extensions import TypedDict, Annotated
import operator
from langgraph.graph import StateGraph,START, END
from agents import agent_analyze,agent_destination,agent_flight, model,agent_combine
from prompts import get_final_response

class StateShare(TypedDict):
    destination_response: str|None
    flight_response: str|None
    query:str
    final: str
    destination_prompt: str
    flight_prompt: str
def classify_intent(state:StateShare)-> dict:
    """Determine query and divide it into 2 prompts"""
    query=state["query"]
    response=agent_analyze.invoke({"messages": [{"role": "user", "content": query}]})
    return {
        "destination_prompt":response["structured_response"]["destination_prompt"],
        "flight_prompt":response["structured_response"]["flight_prompt"]
    }
def get_last_ai_content(response) -> str:
    """
    Lấy nội dung của AIMessage cuối cùng có content không rỗng
    Hỗ trợ nhiều cấu trúc response phổ biến của LangChain / agent
    """
    messages = None
    if isinstance(response, dict) and "messages" in response:
        messages = response["messages"]
    
    # Trường hợp 2: response có key "output" là list messages
    elif isinstance(response, dict) and "output" in response:
        messages = response["output"]
    
    # Trường hợp 3: response chính là list messages
    elif isinstance(response, list):
        messages = response
    
    if not messages:
        return "Không tìm thấy messages trong response"

    # Duyệt ngược để tìm AIMessage cuối cùng có content thật
    for msg in reversed(messages):
        # Kiểm tra các kiểu message phổ biến
        if hasattr(msg, "content") and msg.content and isinstance(msg.content, str):
            # Loại bỏ các AIMessage rỗng (thường xuất hiện sau tool call)
            if msg.content.strip():
                return msg.content
                
        # Một số agent trả về dict thay vì object
        elif isinstance(msg, dict):
            role = msg.get("role") or msg.get("type")
            content = msg.get("content")
            if role in ("assistant", "ai") and content and isinstance(content, str) and content.strip():
                return content
    
    return "Không có nội dung"
def destination_content(state:StateShare)-> dict:
    query=state["destination_prompt"]
    response=agent_destination.invoke({"messages": [{"role": "user", "content": query}]})
    content = get_last_ai_content(response)
    print(content)
    return {
        "destination_response":content
    }

def flight_content(state:StateShare)-> dict:
    query=state["flight_prompt"]
    response=agent_flight.invoke({"messages": [{"role": "user", "content": query}]})
    content = get_last_ai_content(response)
    print(content)
    return {
        "flight_response":content
    }

def combine(state:StateShare)->dict:
    final_query=get_final_response(state["destination_response"],state["flight_response"],state["query"])
    s="-"
    final=agent_combine.invoke({"messages": [{"role": "user", "content": final_query}]})
    return {
        "final":final
    }

from langgraph.checkpoint.memory import MemorySaver
workflow=StateGraph(StateShare)

workflow.add_node("divide_prompt",classify_intent)
workflow.add_node("destination",destination_content)
workflow.add_node("flight",flight_content)
workflow.add_node("combine_result",combine)

workflow.add_edge(START, "divide_prompt")
workflow.add_edge("divide_prompt", "destination")
workflow.add_edge("divide_prompt", "flight")
workflow.add_edge("destination","combine_result")
workflow.add_edge("flight","combine_result")
workflow.add_edge("combine_result",END)

memory = MemorySaver()
app = workflow.compile(checkpointer=memory)