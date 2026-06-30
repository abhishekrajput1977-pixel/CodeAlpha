# TASK 4: Basic Chatbot

# Goal: Build a simple rule-based chatbot. Scope:

# a

# Input from user like: "hello", "how are you", "bye".

# Predefined replies like: "Hi!", "I'm fine, thanks!", "Goodbye!".

# Key Concepts Used: if-elif, functions, loops, input/output


def chatbot():
    print("🤖 ChatBot")
    print("Type 'bye' to exit the chat.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi! How can I help you?")

        elif user == "how are you":
            print("Bot: I'm fine, thanks! How about you?")

        elif user == "what is your name":
            print("Bot: My name is Python ChatBot.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Start the chatbot
chatbot()