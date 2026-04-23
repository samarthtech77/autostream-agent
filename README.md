# AutoStream Conversational AI Agent

A clean, production-ready conversational AI agent built for "AutoStream", a SaaS platform for content creators. The agent operates entirely locally using rule-based algorithms and deterministic state management, avoiding any dependency on external APIs or LLMs.

## Features

- **Intent Detection**: Rule-based categorization of user messages (`greeting`, `inquiry`, `high_intent`).
- **Local RAG System**: Keyword-based retriever that fetches pricing and policy data from a local JSON knowledge base.
- **Controlled Lead Capture Flow**: Step-by-step extraction of user details (Name, Email, Platform) when a high-intent phrase is detected.
- **Robust State Management**: Powered by LangGraph to maintain conversation context across multiple turns.
- **Mock Tool Execution**: Triggers a simulated lead capture function strictly after all required fields are collected.

## Tech Stack

- **Language**: Python 3.9+
- **Framework**: LangGraph
- **Database**: Local JSON file (`knowledge_base.json`)

## How to Run

1. **Clone/Navigate to the directory:**
   Ensure you are in the `autostream-agent` directory.
   
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the CLI Application:**
   ```bash
   python app.py
   ```

## Architecture

This project utilizes **LangGraph** to construct a deterministic state machine for the conversational flow. Unlike typical conversational agents that rely on black-box LLMs, this agent is explicitly rule-based, ensuring 100% predictable behavior, zero API costs, and full offline functionality. 

**State Handling:**
The conversation state is represented as a `TypedDict` (`AgentState`). The graph entry point (`detect_intent`) classifies the user's latest message and triggers conditional routing. Based on the intent, the state routes to a standard greeting, a RAG-based knowledge retriever, or a progressive lead capture node (`collect_lead_info`). This ensures that the agent never asks all lead questions at once, maintaining a natural conversational cadence.

**Why Rule-Based?**
In an environment where stability, cost, and strict compliance are paramount, rule-based systems provide guaranteed outputs. By removing the dependency on external APIs, the system eliminates quota limits, latency from network calls, and hallucination risks, making it highly reliable for initial screening and lead generation.

## WhatsApp Integration (Concept)

To integrate this agent into WhatsApp:
1. **Setup a Webhook**: Deploy a simple Flask or FastAPI server to expose a `/webhook` endpoint.
2. **Connect to WhatsApp API**: Register with the WhatsApp Business API (e.g., using Twilio or Meta's official API) and point the webhook URL to your server.
3. **Handle Incoming Messages**: When a user messages the WhatsApp number, the webhook receives a JSON payload. Extract the text and pass it to the compiled LangGraph `app.invoke(state)`.
4. **Maintain State**: Store the LangGraph state in a fast database (like Redis) keyed by the user's WhatsApp phone number to maintain session context across HTTP requests.
5. **Send Responses**: Use the WhatsApp API to send the agent's generated `response` back to the user.
