# Image Captioning AI 🎨🤖

A beautiful, high-performance web application built with **Streamlit** and the **Salesforce BLIP (Bootstrapping Language-Image Pre-training)** model from Hugging Face. The application automatically analyzes any uploaded image and generates highly descriptive captions.

## Features

- **Upload Image**: Drag and drop or browse local folders to upload files (`PNG`, `JPG`, `JPEG`, `WEBP`).
- **Display Uploaded Image**: Responsive image frame with a premium glassmorphic border.
- **Generate Caption**: Powered by Salesforce's state-of-the-art BLIP model (`Salesforce/blip-image-captioning-base`).
- **Loading Animation**: Custom premium loader spinner displayed during model inference.
- **Download Caption**: Export the generated description directly as a `.txt` file.
- **Copy Caption**: Instant one-click copy to system clipboard using a client-side API.
- **Modern Dark UI**: Premium visual aesthetics using Outfit typography, CSS transitions, and glowing gradient accents.

---

## Prerequisites

Before running the application, make sure you have:
1. **Python 3.8 to 3.11** installed on your system.
2. An active internet connection (to download the Salesforce BLIP model weights on the first run).

---

## Installation & Setup

Follow these steps to set up the project locally:

### 1. Navigate to the Project Directory
```bash
cd ImageCaptionAI
```

### 2. Create a Virtual Environment (Recommended)
This keeps dependencies isolated from your global Python environment.

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Install all the necessary packages listed in `requirements.txt`:
```bash
pip install -r requirements.txt
```

*Note: Depending on your system configuration, installing `torch` might take a few moments. If you have an NVIDIA GPU, verify that you install a CUDA-compatible version of PyTorch for accelerated performance.*

---

## Running the App

Start the Streamlit development server by running:
```bash
streamlit run app.py
```

After starting, Streamlit will print URL endpoints:
```text
  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```
Open your browser and navigate to `http://localhost:8501` to use the application.

---

## Folder Structure

```text
ImageCaptionAI/
│
├── app.py            # Streamlit frontend application with premium UI and interaction controls
├── caption.py        # Model loader and inference function (BLIP)
├── requirements.txt  # Project library dependencies
└── README.md         # Documentation and setup instructions
```

---

## Technical Details

- **Model Caching**: The model is loaded and stored in memory using Streamlit's `@st.cache_resource` decorator. The initial loading of model weights from Hugging Face might take 1-2 minutes depending on your internet connection. Subsequent caption generation steps are extremely fast.
- **Hardware Acceleration**: The application automatically detects if a CUDA-enabled GPU is available. If detected, PyTorch is automatically set to run calculations on the GPU, accelerating caption inference significantly.
