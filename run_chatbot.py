from my_chatbot import MyChatbot

if __name__ == "__main__":
    chatbot = MyChatbot()
    
    chatbot.greeting()

    response = chatbot.respond("What are you seeing on the target?")

    while chatbot.conversation_is_active():
        response = chatbot.respond(response)
        
    chatbot.farewell()