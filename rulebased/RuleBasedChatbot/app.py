import streamlit as st
from chatbot import RuleBasedChatbot
import time

# Set page configuration
st.set_page_config(
    page_title="AI Rule-Based Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium CSS to elevate the design (Aesthetics & responsiveness)
custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

/* Global overrides */
html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e1e2f 0%, #11111d 100%);
    color: #ffffff;
    border-right: 1px solid rgba(255, 255, 255, 0.05);
}

[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
    color: #ff7b00;
    font-weight: 700;
}

/* Main title styling */
.main-title {
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(135deg, #ff7b00 0%, #ffae19 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.1rem;
    text-align: center;
}

.sub-title {
    font-size: 1.1rem;
    color: #666;
    margin-bottom: 2rem;
    text-align: center;
}

/* Chat container and custom speech bubble designs */
.stChatMessage {
    background-color: transparent !important;
    border-radius: 12px;
    padding: 10px;
    margin-bottom: 12px;
    transition: all 0.3s ease;
}

/* User speech bubble styling */
[data-testid="chatAvatarIcon-user"] {
    background-color: #ff7b00 !important;
}

/* Clear button hover effects */
button[kind="secondary"] {
    border-color: #ff7b00 !important;
    color: #ff7b00 !important;
    background-color: transparent !important;
    transition: all 0.3s ease-in-out !important;
}

button[kind="secondary"]:hover {
    background-color: rgba(255, 123, 0, 0.1) !important;
    color: #ff9d42 !important;
    transform: translateY(-2px);
}

/* Sidebar Quick Prompts Styling */
.suggestion-btn-label {
    font-size: 0.85rem;
    color: #ff7b00;
    margin-top: 10px;
    margin-bottom: 5px;
    font-weight: 600;
}

/* Footer styling */
.footer {
    position: fixed;
    bottom: 10px;
    right: 20px;
    font-size: 0.8rem;
    color: rgba(128, 128, 128, 0.7);
}

/* Responsive adjustment */
@media (max-width: 768px) {
    .main-title {
        font-size: 2.2rem;
    }
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# Initialize Chatbot instance
bot = RuleBasedChatbot()

# Initialize Chat History in Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Quick suggestion action handling
if "suggested_prompt" not in st.session_state:
    st.session_state.suggested_prompt = None

# Callback function to handle suggestions click
def select_prompt(prompt_text):
    st.session_state.suggested_prompt = prompt_text

# Sidebar setup
with st.sidebar:
    st.image("https://img.icons8.com/nolan/128/bot.png", width=80)
    st.title("AI Chatbot Settings")
    st.markdown("---")
    
    st.markdown("### 🛠️ Configuration")
    st.info("This is a rule-based AI agent executing regex pattern matching on user input to return optimal predefined actions.")
    
    st.markdown("### 💡 Quick Suggestions")
    st.caption("Click any sample query below to test immediately:")
    
    # Suggestion columns
    suggestions = [
        "Hi there",
        "Tell me a joke",
        "What is today's date?",
        "What is the current time?",
        "What can you do?",
        "Who created you?",
        "How are you?"
    ]
    
    for sug in suggestions:
        if st.button(sug, key=f"btn_{sug}", use_container_width=True):
            select_prompt(sug)
            
    st.markdown("---")
    
    # Action buttons
    if st.button("🧹 Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.suggested_prompt = None
        st.success("Chat history cleared!")
        time.sleep(0.5)
        st.rerun()

    # Statistics / Info panel
    st.markdown("### 📊 Engine Status")
    st.write(f"• **Active Rules:** 13 Patterns")
    st.write(f"• **Total Chats Exchanged:** {len(st.session_state.messages)}")
    st.write("• **Tech Stack:** Python, Streamlit")

# Main Application Layout
st.markdown("<h1 class='main-title'>AI Rule-Based Chatbot</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>Ask me questions, ask for jokes, the date, time, or tell me how you are!</p>", unsafe_allow_html=True)

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    avatar = "👤" if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# Check if a suggestion was clicked
user_query = None
if st.session_state.suggested_prompt:
    user_query = st.session_state.suggested_prompt
    # Reset suggestion state
    st.session_state.suggested_prompt = None

# If no suggestion was clicked, check for chat input
if not user_query:
    user_query = st.chat_input("Say something to the bot...")

# If there is a user message (from either input source)
if user_query:
    # 1. Add and display user message
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_query)
        
    # 2. Get and display bot response
    with st.chat_message("assistant", avatar="🤖"):
        message_placeholder = st.empty()
        
        # Call chatbot engine
        bot_response = bot.get_response(user_query)
        
        # Simulate text stream styling for a premium ChatGPT feel
        full_response = ""
        for word in bot_response.split(" "):
            full_response += word + " "
            time.sleep(0.04)  # Simulate typing delay
            message_placeholder.markdown(full_response + "▌")
            
        message_placeholder.markdown(bot_response)
        
    # Add bot message to history
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    
    # Rerun to update sidebar counters cleanly
    st.rerun()

# Footer credit
st.markdown("<div class='footer'>AI Rule-Based Chatbot v1.0.0</div>", unsafe_allow_html=True)
