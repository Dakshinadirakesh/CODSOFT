#simple chatbot
print("Chatbot: Hello! iam your simple chat.")
while True:     #while loop for unlimited conversation
    user_input=input("You: ")
    if user_input=="exit":      #ending conversation
        print("Chatbot: Goodbye! have a nice day.")
    elif "hello" in user_input:
        print("Chatbot: hello there! how can I help you?")
    elif "how are you" in user_input:
        print("Chatbot: I'm doing great! thanks for asking.")
    elif "your name" in user_input:
        print("Chatbot: Iam a rule-based chatbot created by you!")
    elif "bye" in user_input:
        print("Chatbot: bye!")
        break
    else:
        print("Chatbot: Sorry, I don't understand. come again?")
    