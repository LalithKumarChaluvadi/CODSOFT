"""
Visual styling and CSS utilities for the Streamlit Tic-Tac-Toe app.
Contains custom glassmorphic themes, scoreboard layouts, and animation effects.
"""

import streamlit as st

def inject_custom_css():
    """Injects custom CSS to style the Streamlit app with a modern dark glassmorphic look."""
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');

    /* Global reset and font styling */
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Outfit', sans-serif;
        background: linear-gradient(135deg, #0f0c20 0%, #15102a 50%, #06040a 100%) !important;
        color: #f1f1f7 !important;
    }

    /* Remove default Streamlit header and footer */
    [data-testid="stHeader"] {
        background-color: rgba(0,0,0,0) !important;
    }
    footer {
        visibility: hidden;
    }

    /* Title and Header Styling */
    .title-container {
        text-align: center;
        padding: 2rem 0 1rem 0;
    }
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(45deg, #ff007f, #00f2fe);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 0;
        filter: drop-shadow(0 0 10px rgba(0, 242, 254, 0.3));
    }
    .sub-title {
        font-size: 1.1rem;
        font-weight: 300;
        color: #a0aec0;
        letter-spacing: 1px;
    }

    /* Scoreboard Styling */
    .scoreboard-container {
        display: flex;
        justify-content: space-around;
        align-items: center;
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 1rem;
        margin-bottom: 2rem;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    .score-card {
        text-align: center;
        flex: 1;
    }
    .score-label {
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: #a0aec0;
        margin-bottom: 0.25rem;
    }
    .score-val-x {
        font-size: 2rem;
        font-weight: 800;
        color: #ff007f;
        text-shadow: 0 0 10px rgba(255, 0, 127, 0.4);
    }
    .score-val-o {
        font-size: 2rem;
        font-weight: 800;
        color: #00f2fe;
        text-shadow: 0 0 10px rgba(0, 242, 254, 0.4);
    }
    .score-val-draw {
        font-size: 2rem;
        font-weight: 800;
        color: #e2e8f0;
    }

    /* Interactive Board Styling */
    div[data-testid="column"] {
        display: flex;
        justify-content: center;
        align-items: center;
    }

    /* Style the main grid buttons */
    .stButton > button {
        height: 100px !important;
        width: 100px !important;
        font-size: 2.2rem !important;
        font-weight: 800 !important;
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 16px !important;
        color: #f1f1f7 !important;
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
        backdrop-filter: blur(5px) !important;
        margin: 5px auto !important;
    }
    
    .stButton > button:hover {
        background: rgba(255, 255, 255, 0.08) !important;
        border-color: rgba(255, 255, 255, 0.2) !important;
        transform: scale(1.05) !important;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3) !important;
    }

    .stButton > button:active {
        transform: scale(0.95) !important;
    }

    /* Status Bar Styling */
    .status-container {
        text-align: center;
        background: rgba(255, 255, 255, 0.02);
        border-radius: 12px;
        padding: 0.75rem;
        margin-top: 1.5rem;
        margin-bottom: 1.5rem;
        font-weight: 500;
        letter-spacing: 0.5px;
    }

    /* Styling for Control buttons (Restart, etc) */
    .control-btn > div > div > button {
        width: 100% !important;
        height: 48px !important;
        font-size: 1rem !important;
        background: linear-gradient(45deg, #1f1a3a, #2a2450) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        color: #f1f1f7 !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    .control-btn > div > div > button:hover {
        background: linear-gradient(45deg, #2a2450, #362e66) !important;
        border-color: rgba(255, 255, 255, 0.2) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    }

    /* Dynamic classes targeting cell contents */
    /* Target X (Human) - Neon Pink */
    .x-cell {
        color: #ff007f !important;
        text-shadow: 0 0 10px rgba(255, 0, 127, 0.6) !important;
    }
    
    /* Target O (AI) - Neon Blue */
    .o-cell {
        color: #00f2fe !important;
        text-shadow: 0 0 10px rgba(0, 242, 254, 0.6) !important;
    }

    /* Winning highlight animation */
    @keyframes pulse-glow-win {
        0% { box-shadow: 0 0 10px rgba(0, 255, 127, 0.4), inset 0 0 10px rgba(0, 255, 127, 0.2); }
        50% { box-shadow: 0 0 25px rgba(0, 255, 127, 0.8), inset 0 0 20px rgba(0, 255, 127, 0.4); }
        100% { box-shadow: 0 0 10px rgba(0, 255, 127, 0.4), inset 0 0 10px rgba(0, 255, 127, 0.2); }
    }
    
    .winning-button {
        background: rgba(0, 255, 127, 0.15) !important;
        border: 2px solid #00ff7f !important;
        color: #00ff7f !important;
        text-shadow: 0 0 15px rgba(0, 255, 127, 0.8) !important;
        animation: pulse-glow-win 2s infinite ease-in-out !important;
    }

    /* Thinking spinner animation */
    .spinner {
        display: inline-block;
        width: 1rem;
        height: 1rem;
        vertical-align: text-bottom;
        border: 0.15em solid currentColor;
        border-right-color: transparent;
        border-radius: 50%;
        animation: spinner-border .75s linear infinite;
        margin-right: 0.5rem;
    }
    @keyframes spinner-border {
        to { transform: rotate(360deg); }
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def render_header():
    """Renders the main header title and description."""
    st.markdown(
        """
        <div class="title-container">
            <h1 class="main-title">Tic-Tac-Toe AI</h1>
            <p class="sub-title">Human (X) vs Unbeatable AI (O)</p>
        </div>
        """,
        unsafe_allow_html=True
    )

def render_scoreboard(scores):
    """Renders the score cards with the current scores."""
    st.markdown(
        f"""
        <div class="scoreboard-container">
            <div class="score-card">
                <div class="score-label">Player (X)</div>
                <div class="score-val-x">{scores['X']}</div>
            </div>
            <div class="score-card" style="border-left: 1px solid rgba(255,255,255,0.08); border-right: 1px solid rgba(255,255,255,0.08);">
                <div class="score-label">Draws</div>
                <div class="score-val-draw">{scores['Draws']}</div>
            </div>
            <div class="score-card">
                <div class="score-label">AI (O)</div>
                <div class="score-val-o">{scores['O']}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

def render_status_bar(game):
    """Renders a status bar indicating whose turn it is or the game outcome."""
    if game.winner == 'Draw':
        status_html = '<div class="status-container" style="border-left: 4px solid #cbd5e0; color: #cbd5e0;">It\'s a Draw! 🤝</div>'
    elif game.winner == 'X':
        status_html = '<div class="status-container" style="border-left: 4px solid #ff007f; color: #ff007f; text-shadow: 0 0 5px rgba(255, 0, 127, 0.3);">You Won! 🎉</div>'
    elif game.winner == 'O':
        status_html = '<div class="status-container" style="border-left: 4px solid #00f2fe; color: #00f2fe; text-shadow: 0 0 5px rgba(0, 242, 254, 0.3);">AI Won! 🤖</div>'
    else:
        if game.current_turn == 'X':
            status_html = '<div class="status-container" style="border-left: 4px solid #ff007f; color: #ff007f;">Your Turn (X) 👤</div>'
        else:
            status_html = '<div class="status-container" style="border-left: 4px solid #00f2fe; color: #00f2fe;"><div class="spinner"></div>AI is thinking... 🤖</div>'
    
    st.markdown(status_html, unsafe_allow_html=True)

def generate_dynamic_board_css(board, winning_line=None):
    """
    Generates inline CSS to style cells containing X and O differently,
    and styles cells in the winning combination.
    """
    css_rules = []
    
    row_selectors = {
        0: "div:has(> .board-anchor) + div",
        1: "div:has(> .board-anchor) + div + div",
        2: "div:has(> .board-anchor) + div + div + div"
    }
    
    for idx in range(9):
        r = idx // 3
        c = idx % 3
        
        row_sel = row_selectors[r]
        col_sel = f"div[data-testid='column']:nth-of-type({c+1})"
        btn_sel = f"{row_sel} {col_sel} button"
        
        cell_value = board[idx]
        is_winning = winning_line and idx in winning_line
        
        styles = []
        if is_winning:
            styles.append("background: rgba(0, 255, 127, 0.15) !important")
            styles.append("border: 2px solid #00ff7f !important")
            styles.append("color: #00ff7f !important")
            styles.append("text-shadow: 0 0 15px rgba(0, 255, 127, 0.8) !important")
            styles.append("animation: pulse-glow-win 1.5s infinite ease-in-out !important")
        elif cell_value == 'X':
            styles.append("color: #ff007f !important")
            styles.append("text-shadow: 0 0 10px rgba(255, 0, 127, 0.6), 0 0 20px rgba(255, 0, 127, 0.3) !important")
            styles.append("border-color: rgba(255, 0, 127, 0.3) !important")
        elif cell_value == 'O':
            styles.append("color: #00f2fe !important")
            styles.append("text-shadow: 0 0 10px rgba(0, 242, 254, 0.6), 0 0 20px rgba(0, 242, 254, 0.3) !important")
            styles.append("border-color: rgba(0, 242, 254, 0.3) !important")
            
        if styles:
            rule = f"{btn_sel} {{ {'; '.join(styles)}; }}"
            css_rules.append(rule)
            
    return f"<style>{chr(10).join(css_rules)}</style>"

