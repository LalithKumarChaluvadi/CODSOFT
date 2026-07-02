import os
import streamlit as st
import cv2
import numpy as np
from PIL import Image
from face_detector import FaceDetector
from face_recognizer import FaceRecognizer

# Page Configuration
st.set_page_config(
    page_title="AI Face Detection & Recognition",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium Styling (Vanilla CSS)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
    
    /* Apply font to elements */
    html, body, [class*="css"], .stMarkdown {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Main title layout */
    .title-container {
        padding: 1.5rem 0rem;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(135deg, rgba(26,26,46,0.8) 0%, rgba(22,33,62,0.8) 100%);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(90deg, #00FFCC 0%, #0077FF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .sub-title {
        color: #B0B0C3;
        font-size: 1.1rem;
        margin-top: 0.5rem;
        font-weight: 300;
    }
    
    /* Metric Card Styling */
    .metric-container {
        display: flex;
        justify-content: space-around;
        gap: 1rem;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 1.5rem;
        flex: 1;
        text-align: center;
        backdrop-filter: blur(8px);
        box-shadow: 0 4px 20px rgba(0,0,0,0.2);
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    }
    .metric-card:hover {
        transform: translateY(-4px);
        border-color: rgba(0, 255, 204, 0.3);
        box-shadow: 0 8px 30px rgba(0, 255, 204, 0.1);
    }
    .metric-val {
        font-size: 2.2rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00FFCC, #0077FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .metric-lbl {
        font-size: 0.85rem;
        color: #8E92A7;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-top: 0.5rem;
        font-weight: 600;
    }
    
    /* Custom tags inside sidebar */
    .known-face-tag {
        background-color: rgba(0, 255, 204, 0.1);
        border: 1px solid rgba(0, 255, 204, 0.3);
        color: #00FFCC;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 0.85rem;
        display: inline-block;
        margin: 4px;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

# Configuration Constants
KNOWN_FACES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "known_faces")

# Initialize and Cache Models
@st.cache_resource
def get_models():
    detector = FaceDetector()
    recognizer = FaceRecognizer(KNOWN_FACES_DIR)
    recognizer.load_known_faces()
    return detector, recognizer

detector, recognizer = get_models()

# Helper to draw stylized sci-fi HUD bounding boxes
def draw_hud_box(img, box, name, confidence, is_known=True):
    """
    Draws a stylized corner-bracket bounding box with a status tag.
    """
    x, y, w, h = box
    # Colors (BGR)
    # Cyan/Neon green for known face, Bright Coral for unknown face
    color = (204, 255, 0) if is_known else (60, 76, 231)  
    
    # 1. Draw outer thin rectangle
    cv2.rectangle(img, (x, y), (x + w, y + h), color, 1)
    
    # 2. Draw thick corner brackets
    line_len = int(min(w, h) * 0.18)
    thickness = 3
    # Top-Left
    cv2.line(img, (x, y), (x + line_len, y), color, thickness)
    cv2.line(img, (x, y), (x, y + line_len), color, thickness)
    # Top-Right
    cv2.line(img, (x + w, y), (x + w - line_len, y), color, thickness)
    cv2.line(img, (x + w, y), (x + w, y + line_len), color, thickness)
    # Bottom-Left
    cv2.line(img, (x, y + h), (x + line_len, y + h), color, thickness)
    cv2.line(img, (x, y + h), (x, y + h - line_len), color, thickness)
    # Bottom-Right
    cv2.line(img, (x + w, y + h), (x + w - line_len, y + h), color, thickness)
    cv2.line(img, (x + w, y + h), (x + w, y + h - line_len), color, thickness)

    # 3. Label Text and Background Tag
    label = f"{name} ({confidence}%)" if is_known else "Unknown Face"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.55
    text_thickness = 1
    
    (label_w, label_h), baseline = cv2.getTextSize(label, font, font_scale, text_thickness)
    
    # Position tag above the box, or inside if too close to the top
    tag_y = y - 10 if y - 10 > label_h else y + h + label_h + 10
    
    # Draw tag background
    cv2.rectangle(
        img,
        (x, tag_y - label_h - 6),
        (x + label_w + 10, tag_y + baseline),
        color,
        cv2.FILLED
    )
    
    # Draw dark label text for high contrast on fluorescent tag
    text_color = (0, 0, 0)
    cv2.putText(
        img,
        label,
        (x + 5, tag_y - 2),
        font,
        font_scale,
        text_color,
        text_thickness,
        cv2.LINE_AA
    )

# ----------------- SIDEBAR: DATABASE MANAGEMENT -----------------
with st.sidebar:
    st.image("https://img.icons8.com/nolan/96/face-recognition.png", width=70)
    st.markdown("### Known Face Database")
    
    # Show lists of current known names
    known_names = recognizer.known_names
    if not known_names:
        st.info("Database is empty. Add known faces below.")
    else:
        st.write("Loaded Identities:")
        for name in sorted(list(set(known_names))):
            st.markdown(f'<span class="known-face-tag">👤 {name}</span>', unsafe_allow_html=True)
            
    st.markdown("---")
    st.markdown("### Register New Face")
    
    new_face_name = st.text_input("Person's Name", placeholder="e.g. John Doe")
    uploaded_face_img = st.file_uploader("Upload Profile Image", type=["jpg", "jpeg", "png", "webp"], key="new_face_uploader")
    
    if st.button("Register Identity", use_container_width=True):
        if not new_face_name:
            st.error("Please enter a name first.")
        elif uploaded_face_img is None:
            st.error("Please upload an image first.")
        else:
            # Format filename, e.g. "John Doe" -> "john_doe.jpg"
            clean_name = new_face_name.strip().replace(" ", "_").lower()
            file_extension = os.path.splitext(uploaded_face_img.name)[1]
            if not file_extension:
                file_extension = ".jpg"
            target_path = os.path.join(KNOWN_FACES_DIR, f"{clean_name}{file_extension}")
            
            # Save file
            with open(target_path, "wb") as f:
                f.write(uploaded_face_img.getbuffer())
                
            # Reload Database in-place
            recognizer.load_known_faces()
            st.success(f"Successfully registered {new_face_name.title()}!")
            st.rerun()

    # Delete a registered identity
    if recognizer.known_face_files:
        st.markdown("---")
        st.markdown("### Remove Registered Identity")

        delete_options = [f"{name} — {file_name}" for name, file_name in zip(recognizer.known_names, recognizer.known_face_files)]
        selected_delete = st.selectbox("Select identity to delete", options=delete_options)

        if st.button("Delete Selected Identity", use_container_width=True, key="delete_identity"):
            file_name = selected_delete.split(" — ")[-1]
            if recognizer.delete_known_face(file_name):
                st.success(f"Deleted {file_name} from the known faces database.")
                st.rerun()
            else:
                st.error("Could not delete the selected file. Please try again.")
    else:
        st.info("No registered identities available for deletion.")

# ----------------- MAIN PANEL -----------------
st.markdown("""
<div class="title-container">
    <h1 class="main-title">Face Detection & Recognition</h1>
    <p class="sub-title">Real-time intelligent computer vision powered by OpenCV Haar Cascades and Deep Metric Learning</p>
</div>
""", unsafe_allow_html=True)

# Performance settings
with st.expander("⚙️ Detection Parameters"):
    col1, col2, col3 = st.columns(3)
    with col1:
        scale_factor = st.slider("Scale Factor", min_value=1.05, max_value=1.5, value=1.1, step=0.05, help="How much the image size is reduced at each image scale.")
    with col2:
        min_neighbors = st.slider("Min Neighbors", min_value=1, max_value=10, value=5, step=1, help="Higher values result in fewer detections but with higher quality.")
    with col3:
        tolerance = st.slider("Recognition Tolerance", min_value=0.1, max_value=1.0, value=0.55, step=0.05, help="Lower value is stricter. Threshold for matching a face.")

# Application Tabs
tab_upload, tab_live, tab_snapshot = st.tabs([
    "📂 Process Image", 
    "🎥 Live Stream (Local)", 
    "📸 Webcam Snapshot"
])

# ----------------- TAB 1: IMAGE UPLOAD -----------------
with tab_upload:
    st.markdown("### Upload Image for Processing")
    uploaded_file = st.file_uploader("Choose a face image...", type=["jpg", "jpeg", "png", "webp"])
    
    if uploaded_file is not None:
        # Load image
        file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
        img_bgr = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
        img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
        
        # Run Detection
        detections = detector.detect_faces(img_bgr, scale_factor=scale_factor, min_neighbors=min_neighbors)
        
        boxes = [d['box'] for d in detections]
        confidences = [d['confidence'] for d in detections]
        
        # Run Recognition
        recognized_names = recognizer.recognize_faces(img_rgb, boxes, tolerance=tolerance)
        
        # Draw bounding boxes
        processed_bgr = img_bgr.copy()
        known_count = 0
        unknown_count = 0
        
        for i, box in enumerate(boxes):
            name = recognized_names[i]
            conf = confidences[i]
            is_known = (name != "Unknown")
            
            if is_known:
                known_count += 1
            else:
                unknown_count += 1
                
            draw_hud_box(processed_bgr, box, name, conf, is_known=is_known)
            
        processed_rgb = cv2.cvtColor(processed_bgr, cv2.COLOR_BGR2RGB)
        
        # Metrics Display
        st.markdown(f"""
        <div class="metric-container">
            <div class="metric-card">
                <div class="metric-val">{len(detections)}</div>
                <div class="metric-lbl">Total Faces Detected</div>
            </div>
            <div class="metric-card">
                <div class="metric-val">{known_count}</div>
                <div class="metric-lbl">Recognized Members</div>
            </div>
            <div class="metric-card">
                <div class="metric-val">{unknown_count}</div>
                <div class="metric-lbl">Unknown Visitors</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Image Columns
        col_orig, col_proc = st.columns(2)
        with col_orig:
            st.markdown("#### Original Image")
            st.image(img_rgb, use_column_width=True)
        with col_proc:
            st.markdown("#### Intelligent Detection Overlay")
            st.image(processed_rgb, use_column_width=True)


# ----------------- TAB 2: LIVE WEBCAM STREAM -----------------
with tab_live:
    st.markdown("### Real-time Camera Feed (Requires Local Execution)")
    st.info("Note: The real-time camera feed utilizes your local webcam via OpenCV. Toggle the checkbox below to initiate.")
    
    run_stream = st.checkbox("Initialize Webcam Stream")
    
    if run_stream:
        # Start capture
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            st.error("Error: Could not access the webcam.")
        else:
            # Dynamic output container
            frame_placeholder = st.empty()
            
            # Additional metric container for real-time reporting
            meta_placeholder = st.empty()
            
            # Loop until unchecked
            while run_stream:
                ret, frame = cap.read()
                if not ret:
                    st.error("Failed to retrieve frames from the webcam.")
                    break
                
                # Mirror frame for intuitive webcam feel
                frame = cv2.flip(frame, 1)
                
                # RGB conversion for face_recognition library
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                
                # Detect
                detections = detector.detect_faces(frame, scale_factor=scale_factor, min_neighbors=min_neighbors)
                boxes = [d['box'] for d in detections]
                confidences = [d['confidence'] for d in detections]
                
                # Recognize
                names = recognizer.recognize_faces(frame_rgb, boxes, tolerance=tolerance)
                
                # Draw Box Overlay
                known_count = 0
                unknown_count = 0
                for i, box in enumerate(boxes):
                    name = names[i]
                    conf = confidences[i]
                    is_known = (name != "Unknown")
                    if is_known:
                        known_count += 1
                    else:
                        unknown_count += 1
                    draw_hud_box(frame, box, name, conf, is_known=is_known)
                
                # Update Video Stream
                frame_rgb_display = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_placeholder.image(frame_rgb_display, channels="RGB", use_column_width=True)
                
                # Update stats panel
                meta_placeholder.markdown(f"""
                <div class="metric-container">
                    <div class="metric-card">
                        <div class="metric-val">{len(detections)}</div>
                        <div class="metric-lbl">Active Faces</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-val">{known_count}</div>
                        <div class="metric-lbl">Known Faces</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-val">{unknown_count}</div>
                        <div class="metric-lbl">Unknown Detections</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
            cap.release()


# ----------------- TAB 3: WEBCAM SNAPSHOT -----------------
with tab_snapshot:
    st.markdown("### Browser Camera Snapshot")
    st.write("Ideal for cloud hostings or remote systems. Capture a single snapshot to analyze.")
    
    camera_img = st.camera_input("Take a Snapshot")
    
    if camera_img is not None:
        # Read from file wrapper
        img = Image.open(camera_img)
        img_np = np.array(img)
        
        # Streamlit st.camera_input returns RGB, convert to BGR for OpenCV functions
        img_bgr = cv2.cvtColor(img_np, cv2.COLOR_RGB2BGR)
        img_rgb = img_np
        
        # Run detection & recognition
        detections = detector.detect_faces(img_bgr, scale_factor=scale_factor, min_neighbors=min_neighbors)
        boxes = [d['box'] for d in detections]
        confidences = [d['confidence'] for d in detections]
        
        recognized_names = recognizer.recognize_faces(img_rgb, boxes, tolerance=tolerance)
        
        # Draw Overlays
        processed_bgr = img_bgr.copy()
        known_count = 0
        unknown_count = 0
        for i, box in enumerate(boxes):
            name = recognized_names[i]
            conf = confidences[i]
            is_known = (name != "Unknown")
            if is_known:
                known_count += 1
            else:
                unknown_count += 1
            draw_hud_box(processed_bgr, box, name, conf, is_known=is_known)
            
        processed_rgb = cv2.cvtColor(processed_bgr, cv2.COLOR_BGR2RGB)
        
        # Stats Display
        st.markdown(f"""
        <div class="metric-container">
            <div class="metric-card">
                <div class="metric-val">{len(detections)}</div>
                <div class="metric-lbl">Detected Faces</div>
            </div>
            <div class="metric-card">
                <div class="metric-val">{known_count}</div>
                <div class="metric-lbl">Known Members</div>
            </div>
            <div class="metric-card">
                <div class="metric-val">{unknown_count}</div>
                <div class="metric-lbl">Unknown Faces</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("#### Analysis Result")
        st.image(processed_rgb, use_column_width=True)
