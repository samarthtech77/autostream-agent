def classify_intent(text: str) -> str:
    """
    Classify the intent of the user input based on keyword matching.
    Returns one of: 'greeting', 'inquiry', 'high_intent', 'acknowledgment', 'empty'.
    Defaults to 'inquiry' if no specific keywords match, to try and answer the user.
    """
    if not text.strip():
        return "empty"

    text_lower = text.lower()
    
    # High intent keywords
    high_intent_keywords = ["buy", "subscribe", "start", "pro plan", "i want"]
    if any(keyword in text_lower for keyword in high_intent_keywords):
        return "high_intent"
        
    # Inquiry keywords
    inquiry_keywords = ["price", "plan", "cost", "features", "policy", "refund", "support"]
    if any(keyword in text_lower for keyword in inquiry_keywords):
        return "inquiry"
        
    # Acknowledgment keywords
    ack_keywords = ["sounds good", "ok", "great", "thanks", "thank you", "awesome", "cool", "make sense"]
    if any(keyword in text_lower for keyword in ack_keywords):
        return "acknowledgment"
        
    # Greeting keywords
    greeting_keywords = ["hi", "hello", "hey"]
    words = text_lower.split()
    # Punctuation removal for safe matching
    clean_words = [w.strip(".,!?") for w in words]
    if clean_words and any(keyword in clean_words for keyword in greeting_keywords):
        return "greeting"
        
    # Default fallback
    return "inquiry"
