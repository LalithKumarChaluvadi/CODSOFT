import streamlit as st
from PIL import Image
import io
import time
from caption import load_model, generate_image_caption, generate_cached_caption

# Set page configuration - must be the first Streamlit command
st.set_page_config(
    page_title="Image Captioning AI",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom Premium CSS Styling for Glassmorphism & Dark Aesthetic
custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');

/* Global Font and Background Styling */
html, body, [data-testid="stAppViewContainer"] {
    font-family: 'Outfit', sans-serif;
    background: radial-gradient(circle at top right, #1f1235, #0f0c1b 70%);
    color: #e2e8f0;
}

/* Header style styling */
.header-container {
    text-align: center;
    padding: 2.5rem 1rem;
    margin-bottom: 2rem;
    background: rgba(255, 255, 255, 0.03);
    border-radius: 20px;
    border: 1px solid rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
}

.main-title {
    font-size: 3rem;
    font-weight: 800;
    background: linear-gradient(135deg, #a78bfa, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.5rem;
    letter-spacing: -0.05em;
}

.subtitle {
    font-size: 1.1rem;
    color: #94a3b8;
    font-weight: 300;
}

/* Glassmorphism Container Class */
.glass-panel {
    background: rgba(255, 255, 255, 0.03);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 16px;
    padding: 2rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
}

/* Styled Section Titles */
.section-title {
    font-size: 1.5rem;
    font-weight: 600;
    color: #f8fafc;
    margin-bottom: 1.2rem;
    border-left: 4px solid #8b5cf6;
    padding-left: 10px;
}

/* Customize file uploader styling */
[data-testid="stFileUploader"] {
    background: rgba(255, 255, 255, 0.02);
    border: 2px dashed rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    padding: 1.5rem;
    transition: border-color 0.3s ease;
}
[data-testid="stFileUploader"]:hover {
    border-color: #8b5cf6;
}

/* Custom Gradient Button CSS */
div.stButton > button {
    background: linear-gradient(135deg, #8b5cf6 0%, #3b82f6 100%);
    color: #ffffff;
    font-weight: 600;
    padding: 0.75rem 2rem;
    border-radius: 10px;
    border: none;
    box-shadow: 0 4px 15px rgba(139, 92, 246, 0.4);
    transition: all 0.3s ease;
    width: 100%;
}
div.stButton > button:hover {
    background: linear-gradient(135deg, #a78bfa 0%, #60a5fa 100%);
    box-shadow: 0 6px 20px rgba(139, 92, 246, 0.6);
    transform: translateY(-2px);
}
div.stButton > button:active {
    transform: translateY(0);
}

/* Model Loading Badge Styles */
.status-badge {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 600;
    margin-bottom: 1.5rem;
    border: 1px solid;
}
.status-badge.loading {
    background-color: rgba(245, 158, 11, 0.15);
    color: #f59e0b;
    border-color: rgba(245, 158, 11, 0.3);
}
.status-badge.ready {
    background-color: rgba(16, 185, 129, 0.15);
    color: #10b981;
    border-color: rgba(16, 185, 129, 0.3);
}

/* Result Box Styling */
.caption-result-box {
    background: rgba(139, 92, 246, 0.08);
    border: 1px solid rgba(139, 92, 246, 0.3);
    border-radius: 12px;
    padding: 1.5rem;
    margin-top: 1.5rem;
    font-size: 1.25rem;
    font-weight: 400;
    line-height: 1.6;
    color: #e2e8f0;
    box-shadow: 0 4px 20px rgba(139, 92, 246, 0.1);
}

/* Spinner Custom Styling */
.spinner-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 2rem;
}
.loader {
    border: 4px solid rgba(255, 255, 255, 0.1);
    width: 48px;
    height: 48px;
    border-radius: 50%;
    border-left-color: #8b5cf6;
    animation: spin 1s linear infinite;
    margin-bottom: 1rem;
}
@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

/* Utility to hide streamlit defaults */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
</style>
"""

# Render custom CSS
st.markdown(custom_css, unsafe_allow_html=True)

# Main Title Header Container
st.markdown("""
<div class="header-container">
    <div class="main-title">Image Captioning AI</div>
    <div class="subtitle">Generate descriptions for your images automatically using Salesforce BLIP model</div>
</div>
""", unsafe_allow_html=True)

# Model Loading Section
# We load the model here and display appropriate status badge.
status_placeholder = st.empty()
status_placeholder.markdown('<div class="status-badge loading">⌛ Loading Salesforce BLIP Model...</div>', unsafe_allow_html=True)

try:
    processor, model = load_model()
    status_placeholder.markdown('<div class="status-badge ready">✔ BLIP AI Model Loaded & Ready</div>', unsafe_allow_html=True)
except Exception as e:
    status_placeholder.markdown(f'<div class="status-badge loading">❌ Error loading model: {str(e)}</div>', unsafe_allow_html=True)
    st.error(f"Could not load Hugging Face model. Detail: {e}")
    st.stop()

# Initialize Session State variables if they don't exist
if "generated_caption" not in st.session_state:
    st.session_state.generated_caption = ""
if "last_uploaded_file" not in st.session_state:
    st.session_state.last_uploaded_file = None

# Two-column layout for Upload & Preview vs Caption Actions
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Upload Image</div>', unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Choose an image file...", 
        type=["jpg", "jpeg", "png", "webp"],
        help="Supports JPG, JPEG, PNG, or WEBP formats."
    )
    
    # Check if a new file is uploaded to clear previous caption state
    if uploaded_file != st.session_state.last_uploaded_file:
        st.session_state.generated_caption = ""
        st.session_state.last_uploaded_file = uploaded_file
        
    image = None
    if uploaded_file is not None:
        try:
            # Read raw bytes from the uploaded file and create a fresh buffer image
            image_bytes = uploaded_file.read()
            image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            # Display image in UI with a fixed width compatible with Streamlit's current API
            st.image(image, caption="Uploaded Image Preview", width=600)
        except Exception as e:
            st.error(f"Error opening image: {e}")
            image = None
            image_bytes = None
    else:
        # Placeholder message when no image is uploaded
        st.info("Upload an image in the dropzone above to get started.")
    
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">AI Captioning Controls</div>', unsafe_allow_html=True)
    
    if image is not None:
        # Button triggers generation
        generate_btn = st.button("✨ Generate AI Caption")
        
        # When user clicks the generate button, start loading animation and processing
        if generate_btn:
            # Custom styled loading animation container
            loading_container = st.empty()
            loading_container.markdown("""
            <div class="spinner-container">
                <div class="loader"></div>
                <div style="font-weight: 600; color: #a78bfa;">Analyzing image & generating caption...</div>
            </div>
            """, unsafe_allow_html=True)
            
            try:
                # Add a tiny visual pause for smoother UI feel, then run prediction
                time.sleep(0.3)
                if image_bytes is not None:
                    caption = generate_cached_caption(image_bytes)
                else:
                    caption = generate_image_caption(image, processor, model)
                st.session_state.generated_caption = caption
            except Exception as e:
                st.error(f"Error generating caption: {e}")
            finally:
                loading_container.empty()

        # Check if we have a generated caption in session state to show
        if st.session_state.generated_caption:
            st.markdown("##### Generated Caption:")
            st.markdown(f'<div class="caption-result-box">{st.session_state.generated_caption}</div>', unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Action Buttons Row
            act_col1, act_col2 = st.columns(2)
            
            with act_col1:
                caption_text = st.session_state.generated_caption
                txt_buffer = io.BytesIO(caption_text.encode('utf-8'))
                
                st.download_button(
                    label="💾 Download Caption",
                    data=txt_buffer,
                    file_name="caption.txt",
                    mime="text/plain",
                    help="Click to download caption as a text file."
                )
                
            with act_col2:
                copy_html = f"""
                <div style="padding: 0px; margin: 0px;">
                    <textarea id="captionTextArea" style="display:none;">{caption_text}</textarea>
                    <button onclick="copyToClipboard()" style="
                        background: linear-gradient(135deg, #06b6d4 0%, #0891b2 100%);
                        color: #ffffff;
                        font-weight: 600;
                        padding: 11px 24px;
                        border-radius: 10px;
                        border: none;
                        box-shadow: 0 4px 15px rgba(6, 182, 212, 0.4);
                        cursor: pointer;
                        font-family: 'Outfit', sans-serif;
                        font-size: 14px;
                        width: 100%;
                        transition: all 0.3s ease;
                    ">📋 Copy Caption</button>
                </div>
                <script>
                function copyToClipboard() {{
                    var copyText = document.getElementById("captionTextArea");
                    copyText.style.display = "block";
                    copyText.select();
                    copyText.setSelectionRange(0, 99999);
                    try {{
                        document.execCommand("copy");
                        alert("Caption copied to clipboard!");
                    }} catch (err) {{
                        console.error("Fallback copy failed", err);
                    }}
                    copyText.style.display = "none";
                }}
                </script>
                """
                st.components.v1.html(copy_html, height=120)
    else:
        st.write("Please upload an image to enable controls.")
        
    st.markdown('</div>', unsafe_allow_html=True)
