import sys
import os

# Add current directory to path so imports work correctly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent.graph import build_graph

def main():
    print("Initializing AutoStream Conversational Agent...")
    app = build_graph()
    
    print("\n================ AUTO STREAM AGENT DEMO ================")
    print("Type 'exit' or 'quit' to end the chat.")
    print("========================================================\n")
    
    # Initialize state
    state = {
        "messages": [],
        "intent": None,
        "user_name": None,
        "user_email": None,
        "user_platform": None,
        "lead_collected": False,
        "has_subscribed": False,
        "response": None,
        "next_field_to_collect": None
    }
    
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ['exit', 'quit']:
                print("\nAgent: Goodbye!")
                break
                
            state["messages"].append(user_input)
            
            # Run graph
            result = app.invoke(state)
            
            # Update local state with new state
            state = result
            
            # Print response
            response = state.get("response", "I'm not sure how to respond to that.")
            print(f"Agent: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\nAgent: Goodbye!")
            break
        except Exception as e:
            print(f"\n[Error] {e}\n")

if __name__ == "__main__":
    main()
