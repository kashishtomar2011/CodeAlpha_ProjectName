def chatbox(user_input):
    if user_input.lower() == "hi":
        return "hello"
    elif user_input.lower() == "how are you?":
        return "I am fine, thanks!"
    elif user_input.lower() == "bye":
        return "goodbye"
    else:
        return "sorry , I don't understand that."
    
    # example usage
def run_chatbot():
    print("Chatbot is ready! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = chatbox(user_input)
        print("Bot:", response)
        if user_input.lower() == "bye":
            break
run_chatbot()

