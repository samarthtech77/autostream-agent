from agent.state import AgentState
from utils.intent_classifier import classify_intent
from rag.retriever import retrieve_info
from tools.lead_tool import mock_lead_capture

def detect_intent(state: AgentState) -> AgentState:
    """
    Determines the intent of the latest user message.
    """
    latest_message = state["messages"][-1] if state["messages"] else ""
    
    # If the user has already subscribed, intercept high intent.
    intent = classify_intent(latest_message)
    
    if intent == "high_intent" and state.get("has_subscribed"):
        intent = "already_subscribed"
    
    # If we are already in the middle of lead collection and it's not finished,
    # maintain the 'high_intent' state so we don't get derailed.
    if state.get("intent") == "high_intent" and not state.get("lead_collected"):
        intent = "high_intent"
        
    return {**state, "intent": intent}

def retrieve_and_respond(state: AgentState) -> AgentState:
    """
    Handles general inquiries by retrieving information from the local knowledge base.
    """
    latest_message = state["messages"][-1] if state["messages"] else ""
    info = retrieve_info(latest_message)
    return {**state, "response": info}

def handle_greeting(state: AgentState) -> AgentState:
    """
    Returns a standard greeting response.
    """
    response = "Hello! Welcome to AutoStream. How can I help you today?"
    return {**state, "response": response}

def handle_acknowledgment(state: AgentState) -> AgentState:
    """
    Handles acknowledgments like 'sounds good' or 'thanks'.
    """
    response = "Glad to hear that! Let me know if you'd like help getting started."
    return {**state, "response": response}

def handle_already_subscribed(state: AgentState) -> AgentState:
    """
    Handles the case where the user tries to subscribe again.
    """
    response = "We've already captured your details. Our team will reach out to you soon."
    return {**state, "response": response}

def handle_empty(state: AgentState) -> AgentState:
    """
    Handles empty messages outside of the lead capture flow.
    """
    response = "I didn't catch that. How can I help you today?"
    return {**state, "response": response}

def collect_lead_info(state: AgentState) -> AgentState:
    """
    Collects lead information step-by-step with validation.
    """
    latest_message = state["messages"][-1] if state["messages"] else ""
    field_to_collect = state.get("next_field_to_collect")
    
    updates = {}
    
    # Validation flags
    is_valid = True
    validation_error = ""

    if field_to_collect:
        if not latest_message.strip():
            is_valid = False
            # Determine appropriate prompt based on field
            if field_to_collect == "user_name":
                validation_error = "Could you please provide your name?"
            elif field_to_collect == "user_email":
                validation_error = "Could you please provide your email address?"
            elif field_to_collect == "user_platform":
                validation_error = "Could you please provide your platform? (e.g., Youtube, Instagram)"
        elif field_to_collect == "user_email":
            if "@" not in latest_message or "." not in latest_message:
                is_valid = False
                validation_error = "That doesn't look like a valid email. Please enter a valid email address."
    
    if is_valid and field_to_collect:
        if field_to_collect == "user_name":
            updates["user_name"] = latest_message
        elif field_to_collect == "user_email":
            updates["user_email"] = latest_message
        elif field_to_collect == "user_platform":
            updates["user_platform"] = latest_message
    elif not is_valid:
        # If invalid, prompt again without advancing
        updates["response"] = validation_error
        return {**state, **updates}

    # Determine what to ask next based on current state + updates
    current_name = updates.get("user_name", state.get("user_name"))
    current_email = updates.get("user_email", state.get("user_email"))
    current_platform = updates.get("user_platform", state.get("user_platform"))
    
    if not current_name:
        updates["next_field_to_collect"] = "user_name"
        updates["response"] = "Great! Let's get you set up. What is your name?"
    elif not current_email:
        updates["next_field_to_collect"] = "user_email"
        if updates.get("user_name"):
            updates["response"] = f"Nice to meet you, {current_name}! What is your email address?"
        else:
            # Fallback if name was already in state
            updates["response"] = f"Nice to meet you, {current_name}! What is your email address?"
    elif not current_platform:
        updates["next_field_to_collect"] = "user_platform"
        # The demo script responds exactly with "Thanks! Lastly, what platform do you primarily create content for? (e.g., Youtube, Instagram)"
        updates["response"] = "Thanks! Lastly, what platform do you primarily create content for? (e.g., Youtube, Instagram)"
    else:
        # All fields collected
        updates["next_field_to_collect"] = None
        updates["lead_collected"] = True
        updates["response"] = "Awesome! Everything is set." # This will be overwritten by trigger_tool
        
    return {**state, **updates}

def trigger_tool(state: AgentState) -> AgentState:
    """
    Executes the final lead capture tool once all fields are collected.
    """
    mock_lead_capture(state["user_name"], state["user_email"], state["user_platform"])
    
    response = "Your information has been successfully collected. Our team will contact you shortly."
    
    # Reset intent and lead collection state to allow further chat, but mark as subscribed
    updates = {
        "response": response,
        "intent": None,
        "next_field_to_collect": None,
        "user_name": None,
        "user_email": None,
        "user_platform": None,
        "lead_collected": False,
        "has_subscribed": True
    }
    
    return {**state, **updates}
