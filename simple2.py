# Basic Chatbot Program

print("🤖 Simple Chatbot")
print("Type 'bye' to exit the chatbot.\n")

# Start chatbot loop
while True:

    # Get user input
    user_input = input("You: ").lower()

    # Chatbot responses
    if user_input == "hello":
        print("Bot: Hi!")

    elif user_input == "how are you":
        print("Bot: I am fine, thanks!")

    elif user_input == "what is your name":
        print("Bot: I am a Python Chatbot.")

    elif user_input == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")