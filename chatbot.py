def chatbot():
    print("🤖 Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input == "bye":
            print("🤖 Chatbot: Goodbye! Have a nice day 😊")
            break

        elif "hello" in user_input or "hi" in user_input:
            print("🤖 Chatbot: Hello! How can I help you?")

        elif "how are you" in user_input:
            print("🤖 Chatbot: I'm doing great! Thanks for asking 😄")

        elif "your name" in user_input:
            print("🤖 Chatbot: I'm a rule-based AI chatbot.")

        elif "help" in user_input:
            print("🤖 Chatbot: I can answer simple questions. Try saying hello!")

        elif "time" in user_input:
            from datetime import datetime
            print("🤖 Chatbot: Current time is", datetime.now().strftime("%H:%M:%S"))

        else:
            print("🤖 Chatbot: Sorry, I don't understand that.")

chatbot()
