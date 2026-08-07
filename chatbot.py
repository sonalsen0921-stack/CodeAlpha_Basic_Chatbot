print("Welcome to CodeAlpha Chatbot")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi!")

    elif user == "how are you":
        print("Bot: I'm fine, thanks!")

    elif user == "thanks":
        print("Bot: You're welcome!")

    elif user == "what is your name":
        print("Bot: My name is CodeAlpha Chatbot.")

    elif user == "help":
        print("Bot: You can type hello, how are you, thanks, what is your name, or bye.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")