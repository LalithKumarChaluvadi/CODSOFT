from responses import find_response

class RuleBasedChatbot:
    def __init__(self, name="AI Rule-Based Chatbot"):
        self.name = name

    def get_response(self, user_message: str) -> str:
        """
        Receives a user message and returns the chatbot's response
        based on the pattern matching rules.
        """
        if not user_message or not user_message.strip():
            return "Please type something so I can respond! 💬"
            
        return find_response(user_message)
