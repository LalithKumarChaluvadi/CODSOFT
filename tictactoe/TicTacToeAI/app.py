import streamlit as st
import time
from game import TicTacToeGame
from utils import (
    inject_custom_css, 
    render_header, 
    render_scoreboard, 
    render_status_bar, 
    generate_dynamic_board_css
)

# Set page layout and config
st.set_page_config(
    page_title="Tic-Tac-Toe AI",
    page_icon="🎮",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Initialize the game in session state if not already present
if 'game' not in st.session_state:
    st.session_state.game = TicTacToeGame()

game = st.session_state.game

# Inject custom glassmorphic styling
inject_custom_css()

# Render Title
render_header()

# Render Scoreboard
render_scoreboard(game.scores)

# Render Status Bar (Whose turn, who won, thinking status)
render_status_bar(game)

# Board Anchor for CSS targeting
st.markdown('<div class="board-anchor"></div>', unsafe_allow_html=True)

# Generate and inject dynamic board cell styling
dynamic_css = generate_dynamic_board_css(game.board, game.winning_line)
st.markdown(dynamic_css, unsafe_allow_html=True)

# Board Container
board_container = st.container()

# Render Board
with board_container:
    for row in range(3):
        cols = st.columns(3)
        for col in range(3):
            idx = row * 3 + col
            cell_value = game.board[idx]
            
            # Determine cell display label (X, O, or space)
            display_label = cell_value if cell_value else " "
            
            # Key for the Streamlit button
            btn_key = f"cell_{idx}"
            
            # Render button. If it is clicked, register the human move.
            with cols[col]:
                # If game is over or cell is filled, disable the button
                disabled = game.game_over or cell_value is not None or game.ai_thinking
                
                if st.button(display_label, key=btn_key, disabled=disabled):
                    if game.make_move(idx):
                        # Trigger AI turn if game is not over
                        if not game.game_over:
                            game.ai_thinking = True
                            st.rerun()


# Handle AI's turn
if game.ai_thinking and not game.game_over:
    # Introduce a short delay to simulate "thinking" for realistic experience
    with st.spinner(""):
        time.sleep(0.6)
    
    # Calculate and make AI move
    game.make_ai_move()
    game.ai_thinking = False
    
    # Check if AI won to trigger appropriate effects
    if game.winner == 'O':
        st.snow()  # Cool effect when AI wins (or player loses)
    st.rerun()

# Celebratory effects if human wins (though minimax AI should prevent this)
if game.game_over and game.winner == 'X':
    st.balloons()

st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)

# Control Buttons
col_reset_game, col_reset_scores = st.columns(2)

with col_reset_game:
    st.markdown('<div class="control-btn">', unsafe_allow_html=True)
    if st.button("🔄 Restart Game", key="restart_game_btn"):
        game.reset_game()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with col_reset_scores:
    st.markdown('<div class="control-btn">', unsafe_allow_html=True)
    if st.button("🗑️ Reset Scoreboard", key="reset_scores_btn"):
        game.reset_scores()
        game.reset_game()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
