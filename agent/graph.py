from langgraph.graph import StateGraph, END
from agent.state import AgentState
from agent.nodes import (
    detect_intent, 
    handle_greeting, 
    retrieve_and_respond, 
    collect_lead_info, 
    trigger_tool,
    handle_acknowledgment,
    handle_already_subscribed,
    handle_empty
)

def route_based_on_intent(state: AgentState) -> str:
    intent = state.get("intent")
    if intent == "greeting":
        return "handle_greeting"
    elif intent == "acknowledgment":
        return "handle_acknowledgment"
    elif intent == "already_subscribed":
        return "handle_already_subscribed"
    elif intent == "high_intent":
        return "collect_lead_info"
    elif intent == "empty":
        return "handle_empty"
    else:
        # Default to inquiry
        return "retrieve_and_respond"

def check_lead_status(state: AgentState) -> str:
    if state.get("lead_collected"):
        return "trigger_tool"
    return END

def build_graph():
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("detect_intent", detect_intent)
    workflow.add_node("handle_greeting", handle_greeting)
    workflow.add_node("handle_acknowledgment", handle_acknowledgment)
    workflow.add_node("handle_already_subscribed", handle_already_subscribed)
    workflow.add_node("handle_empty", handle_empty)
    workflow.add_node("retrieve_and_respond", retrieve_and_respond)
    workflow.add_node("collect_lead_info", collect_lead_info)
    workflow.add_node("trigger_tool", trigger_tool)
    
    # Add edges
    workflow.set_entry_point("detect_intent")
    
    # Conditional routing from detect_intent
    workflow.add_conditional_edges(
        "detect_intent",
        route_based_on_intent,
        {
            "handle_greeting": "handle_greeting",
            "handle_acknowledgment": "handle_acknowledgment",
            "handle_already_subscribed": "handle_already_subscribed",
            "handle_empty": "handle_empty",
            "retrieve_and_respond": "retrieve_and_respond",
            "collect_lead_info": "collect_lead_info"
        }
    )
    
    workflow.add_edge("handle_greeting", END)
    workflow.add_edge("handle_acknowledgment", END)
    workflow.add_edge("handle_already_subscribed", END)
    workflow.add_edge("handle_empty", END)
    workflow.add_edge("retrieve_and_respond", END)
    
    # Conditional routing from collect_lead_info
    workflow.add_conditional_edges(
        "collect_lead_info",
        check_lead_status,
        {
            "trigger_tool": "trigger_tool",
            END: END
        }
    )
    
    workflow.add_edge("trigger_tool", END)
    
    return workflow.compile()
