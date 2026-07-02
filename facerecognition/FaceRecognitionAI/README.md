# AI Face Detection & Recognition Dashboard

A high-performance, visually stunning web application for Face Detection and Face Recognition built using **Python**, **Streamlit**, **OpenCV**, and the **`face_recognition`** deep learning library.

This app features a custom HUD (Heads-Up Display) styled user interface, supports image uploads, webcam snapshots, and live local webcam streaming, along with an integrated database register to add new face identities on the fly.

---

## Features

- **Double Analysis Pipeline**:
  - **OpenCV Haar Cascades** for fast face detection (bounding box localization) and confidence tracking.
  - **`face_recognition` (dlib ResNet)** for face embedding generation and 128D metric matching.
- **Three Processing Modes**:
  - **📂 Process Image**: Upload a file (JPEG, PNG, WEBP), view original vs. processed outputs side-by-side, and see metrics.
  - **🎥 Live Stream (Local)**: Runs a real-time OpenCV stream loop from your local webcam inside the browser window.
  - **📸 Webcam Snapshot**: Capture a quick snapshot via the native browser interface.
- **Dynamic Register System**: Upload a photo and enter a name in the sidebar to instantly add them to the database without restarting the app.
- **Sci-Fi HUD Overlays**: Custom fluorescent bounding boxes with corner brackets and confidence ratings.

---

## Directory Structure

```text
FaceRecognitionAI/
├── app.py                  # Streamlit application UI & frame loop
├── face_detector.py        # OpenCV Haar Cascade face detector
├── face_recognizer.py      # face_recognition wrapper & database loader
├── requirements.txt        # Package dependencies
├── README.md               # Documentation & Setup guide
└── known_faces/            # Database for registered face images
    └── README.md           # Instructions for known faces folder
```

---

## Setup & Installation

### Prerequisite (Windows-specific)
The `face_recognition` library requires `dlib`, which compiles C++ code. To install it on Windows:
1. Download and install **[Visual Studio Community Edition](https://visualstudio.microsoft.com/downloads/)**.
2. During installation, select **Desktop development with C++** workload. Make sure **MSVC** and **C++ CMake tools for Windows** are checked.
3. Install CMake in your Python environment:
   ```bash
   pip install cmake
   ```

### 1. Clone or Move into the Project Folder
Open your terminal/command prompt and navigate to the project directory:
```bash
cd FaceRecognitionAI
```

### 2. Create and Activate a Virtual Environment (Recommended)
```bash
# Create environment
python -m venv venv

# Activate on Windows (PowerShell)
venv\Scripts\Activate.ps1

# Activate on Windows (CMD)
venv\Scripts\activate.bat

# Activate on macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
Install all package requirements:
```bash
pip install -r requirements.txt
```

---

## How to Run the Application

Start the Streamlit dashboard by running:
```bash
streamlit run app.py
```
This will start a local server and automatically open the application in your default web browser (typically at `http://localhost:8501`).

---

## How to Use

### Adding Known Faces
There are two ways to register faces in the database:
1. **Via the Browser UI (Sidebar)**:
   - Enter the name of the person (e.g. `John Doe`).
   - Upload a clear photo of their face.
   - Click **Register Identity**. The database reloads in real-time.
2. **Via Filesystem**:
   - Save a profile picture of the person in the `known_faces/` folder.
   - Name the file after the person (e.g., `albert_einstein.jpg`). The app will automatically format this name to "Albert Einstein".

### Adjusting Parameters (Expander Menu)
- **Scale Factor**: Fine-tune Haar Cascade detection sensitivity. Lower values (e.g., `1.05`) detect smaller/further faces but are slower and might cause false positives.
- **Min Neighbors**: Set the quality filter. High values (e.g., `6` or `7`) reduce false detections but may miss partially obscured faces.
- **Recognition Tolerance**: Adjust the strictness of face matching. Lower values (e.g., `0.4`) require a very close match; higher values (e.g., `0.7`) allow more tolerance but increase the risk of misidentification.
