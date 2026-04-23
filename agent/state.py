from typing import TypedDict, List, Optional

class AgentState(TypedDict):
    """
    State dictionary for the LangGraph agent.
    """
    messages: List[str]          # History of user messages
    intent: Optional[str]        # 'greeting', 'inquiry', 'high_intent', 'acknowledgment', 'already_subscribed'
    user_name: Optional[str]
    user_email: Optional[str]
    user_platform: Optional[str]
    lead_collected: bool
    has_subscribed: bool         # Tracks if the user has completed lead capture in this session
    response: Optional[str]      # The agent's generated response to print
    next_field_to_collect: Optional[str] # Helper to know what to ask next
