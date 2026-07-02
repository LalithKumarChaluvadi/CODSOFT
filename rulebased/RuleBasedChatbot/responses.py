import re
import datetime
import random

# Predefined list of clean, funny jokes
JOKES = [
    "Why don't scientists trust atoms? Because they make up everything! ⚛️",
    "Why did the scarecrow win an award? Because he was outstanding in his field! 🌾",
    "Why don't skeletons fight each other? They don't have the guts! 💀",
    "What do you call a fake noodle? An impasta! 🍝",
    "How does a penguin build its house? Igloos it together! 🐧",
    "Why did the bicycle fall over? Because it was two-tired! 🚲",
    "What do you call a sleeping dinosaur? A dino-snore! 🦖",
    "Why was the math book sad? Because it had too many problems! 📐"
]

def get_joke():
    """Returns a random joke from the JOKES list."""
    return random.choice(JOKES)

def get_current_date():
    """Returns today's date formatted nicely."""
    now = datetime.datetime.now()
    return f"Today is {now.strftime('%A, %B %d, %Y')}. 📅"

def get_current_time():
    """Returns the current time formatted nicely."""
    now = datetime.datetime.now()
    return f"The current time is {now.strftime('%I:%M %p')}. ⏰"

# Define patterns and their corresponding responses (either strings or callable functions)
RULES = [
    {
        "patterns": [r"\b(hi|hello|hey|greetings|hola|heyy+)\b"],
        "response": "Hello! 👋 How can I help you today?"
    },
    {
        "patterns": [r"\bgood\s+morning\b"],
        "response": "Good morning! ☀️ Hope you have a wonderful and productive day ahead!"
    },
    {
        "patterns": [r"\bgood\s+afternoon\b"],
        "response": "Good afternoon! 🌤️ Hope your day is going well! How can I assist you?"
    },
    {
        "patterns": [r"\bgood\s+evening\b"],
        "response": "Good evening! 🌆 How has your day been? How can I help you tonight?"
    },
    {
        "patterns": [r"\b(how\s+are\s+you|how's\s+it\s+going|how\s+are\s+things)\b"],
        "response": "I'm doing great, thank you for asking! 😊 I'm always ready to chat. How are you doing today?"
    },
    {
        "patterns": [r"\b(what\s+is\s+your\s+name|who\s+are\s+you|what\s+should\s+i\s+call\s+you)\b"],
        "response": "I am AI Rule-Based Chatbot! 🤖 A smart assistant powered by Python and Streamlit."
    },
    {
        "patterns": [r"\b(who\s+created\s+you|who\s+made\s+you|who\s+is\s+your\s+creator|who\s+built\s+you)\b"],
        "response": "I was created by a talented developer using Python and Streamlit! 💻"
    },
    {
        "patterns": [r"\b(what\s+can\s+you\s+do|what\s+are\s+your\s+features|help|capabilities)\b"],
        "response": (
            "Here is what I can do for you: \n"
            "• Respond to greetings (Hi, Good morning/afternoon/evening)\n"
            "• Answer questions like 'How are you?' or 'What is your name?'\n"
            "• Tell you who created me\n"
            "• Share today's date (📅) and current time (⏰)\n"
            "• Tell you a funny joke (😂)\n"
            "• Politely say goodbye or accept thank yous!\n"
            "Try asking me: *'Tell me a joke'* or *'What is today's date?'*"
        )
    },
    {
        "patterns": [r"\b(joke|tell\s+me\s+a\s+joke|make\s+me\s+laugh|crack\s+a\s+joke)\b"],
        "response": get_joke
    },
    {
        "patterns": [r"\b(date|today's\s+date|what\s+is\s+the\s+date|what\s+day\s+is\s+it)\b"],
        "response": get_current_date
    },
    {
        "patterns": [r"\b(time|current\s+time|what\s+time\s+is\s+it|tell\s+me\s+the\s+time)\b"],
        "response": get_current_time
    },
    {
        "patterns": [r"\b(thank\s+you|thanks|thankyou|much\s+appreciated)\b"],
        "response": "You're very welcome! 😊 Always happy to help."
    },
    {
        "patterns": [r"\b(bye|goodbye|see\s+you|tata|farewell|exit)\b"],
        "response": "Goodbye! 👋 Have a wonderful day, and hope to chat with you again soon!"
    }
]

def find_response(user_message: str) -> str:
    """
    Evaluates the user's message against rules using regular expressions.
    Returns the appropriate response, or a fallback message if no rule matches.
    """
    # Normalize user message
    cleaned_message = user_message.lower().strip()
    
    for rule in RULES:
        for pattern in rule["patterns"]:
            if re.search(pattern, cleaned_message):
                response_val = rule["response"]
                # If it's a function (like joke, date, time), call it
                if callable(response_val):
                    return response_val()
                return response_val
                
    # Fallback response
    return "Sorry, I didn't understand that. Can you ask something else?"
