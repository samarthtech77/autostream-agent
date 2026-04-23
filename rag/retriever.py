import json
from config import KB_PATH

# Load knowledge base once when module is imported
with open(KB_PATH, "r", encoding="utf-8") as f:
    knowledge_base = json.load(f)

def retrieve_info(query: str) -> str:
    """
    Basic rule-based retriever that searches the JSON database for keywords.
    """
    query_lower = query.lower()
    results = []
    
    # Search pricing
    if "price" in query_lower or "plan" in query_lower or "cost" in query_lower or "basic" in query_lower or "pro" in query_lower:
        results.append("Pricing Plans:")
        for plan, details in knowledge_base.get("pricing", {}).items():
            results.append(f"- {plan.capitalize()}: {details}")
            
    # Search policies
    if "policy" in query_lower or "refund" in query_lower:
        results.append(f"Refund Policy: {knowledge_base.get('policies', {}).get('refund', '')}")
    if "support" in query_lower:
        results.append(f"Support Policy: {knowledge_base.get('policies', {}).get('support', '')}")
        
    # Check features/general inquiry
    if "features" in query_lower:
        results.append("We offer a Basic plan ($29/mo, 10 videos/mo, 720p) and a Pro plan ($79/mo, unlimited videos, 4K, AI captions).")
        
    if results:
        return "\n".join(results)
    
    return "I couldn't find specific information about that. Could you clarify your question about pricing or policies?"
