from src.chatbot import ChatBot

if __name__ == "__main__":
    chatbot = ChatBot()
    print("Health topic lookup. Type a topic name or 'exit' to quit.")
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user_input.strip().lower() == "exit":
            break
        response = chatbot.get_response(user_input)
        print("Bot:", response)
