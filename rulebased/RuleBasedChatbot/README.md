# AI Rule-Based Chatbot 🤖

A clean, responsive, and modern rule-based chatbot application built using Python and Streamlit. This app features a ChatGPT-style interface with animations, dark themes, and robust pattern/keyword matching capabilities.

## 🌟 Features
- **ChatGPT-Style Layout:** Highly polished chat bubbles for both user and assistant.
- **Pattern & Keyword Matching:** Robust pattern processing using Regular Expressions (regex) to handle various query structures.
- **Dynamic & Static Responses:** Supports static strings (e.g. greetings) and dynamic functions (e.g. current system date/time, random jokes).
- **Interactive Sidebar:**
  - Dynamic Suggestion buttons (click to ask immediately).
  - Live statistics monitor (Total chats exchanged, rule counts).
  - Chat state management (Clear Chat History button).
- **Premium Styling:** Customized fonts, custom theme integration, micro-animations (like message typing simulation), and responsive layout.
- **Fallback Response:** Gracefully handles unknown queries with a friendly fallback reply.

---

## 📂 Project Structure
```text
RuleBasedChatbot/
│
├── app.py           # Streamlit application UI and chat routing
├── chatbot.py       # Core Chatbot engine class
├── responses.py     # Regex rules, dynamic actions, and match finding logic
├── requirements.txt # Project dependency list
└── README.md        # Documentation
```

---

## 🛠️ Installation

Follow these steps to set up the project locally:

### 1. Clone the Repository
```bash
git clone <repository-url>
cd RuleBasedChatbot
```

### 2. Set Up a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run

Launch the Streamlit app using the command line:

```bash
streamlit run app.py
```

The application will start, and a browser window should automatically open at `http://localhost:8501`.

---

## 📝 Supported Queries (Case-Insensitive)
Here are some of the patterns this chatbot can recognize and respond to:
* **Greetings:** `hi`, `hello`, `hey`, `greetings`, `hola`
* **Time-Based Greetings:** `good morning`, `good afternoon`, `good evening`
* **Conversational Questions:** `how are you`, `what is your name`, `who created you`
* **Capabilities:** `what can you do`, `help`
* **Jokes:** `tell me a joke`, `make me laugh`, `crack a joke`
* **Live System Info:**
  * **Today's Date:** `tell me today's date`, `what day is it`
  * **Current Time:** `tell me current time`, `what time is it`
* **Polite Closures:** `thank you`, `thanks`, `bye`, `goodbye`

---

## 📸 Screenshots

*(Placeholders for future screenshots)*

### Chat Interface
![Chat Interface Placeholder](https://via.placeholder.com/800x450.png?text=Rule-Based+Chatbot+Chat+Interface)

### Sidebar Controls & History Clear
![Sidebar Options Placeholder](https://via.placeholder.com/800x450.png?text=Rule-Based+Chatbot+Sidebar+Controls)
