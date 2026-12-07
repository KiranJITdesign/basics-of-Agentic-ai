# Day 1 - Session 1: Your First AI Chatbot
import requests
import json

# Ollama runs locally on port 11434
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

def ask_ai(message, history=[]):
    """Send a message to Llama 3.2 and get a response"""
    
    # Build conversation context
    context = ""
    for msg in history[-4:]:  # last 4 exchanges
        context += f"User: {msg['user']}\nAssistant: {msg['ai']}\n"
    
    full_prompt = f"""{context}User: {message}\nAssistant:"""
    
    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": full_prompt,
        "stream": False,
        "options": {"temperature": 0.7, "num_predict": 500}
    })
    
    return response.json()["response"]

def main():
    print("AI Chatbot powered by Llama 3.2 (type 'quit' to exit)")
    print("-" * 50)
    
    history = []
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("Goodbye!")
            break
        
        if not user_input:
            continue
        
        print("AI: Thinking...", end="\r")
        response = ask_ai(user_input, history)
        print(f"AI: {response}")
        
        history.append({"user": user_input, "ai": response})

if __name__ == "__main__":
    main()