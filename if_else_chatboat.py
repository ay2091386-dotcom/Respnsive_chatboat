def chatbot():
    print("Chatbot: Hi! I'm a simple chatbot. Type 'exit' to end the chat.")
    
    while True:
        user_input = input("You: ").lower()

        if user_input == 'exit':
        print(" Chatbot: Goodbye! Have a great day.")
        break

        # Greetings
        elif "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello! How can I assist you today?")
        
        # Asking about chatbot
        elif "who are you" in user_input or "what are you" in user_input:
            print(" Chatbot: I’m a rule-based chatbot created using Python.")

        # Asking about time
        elif "time" in user_input:
            from datetime import datetime
            now = datetime.now().strftime("%H:%M:%S")
            print(f"Chatbot: The current time is {now}")
        
        # Asking for help
        elif "help" in user_input:
            print(" Chatbot: You can ask me about the time, introduce yourself, or just chat!")

        # Fallback/default response
        else:
            print(" Chatbot: I'm sorry, I don't understand that. Can you try something else?")

# Run the chatbot
chatbot()

