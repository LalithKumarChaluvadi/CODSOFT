import io
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import streamlit as st

# Define the model ID from Hugging Face
MODEL_ID = "Salesforce/blip-image-captioning-base"

def get_device() -> torch.device:
    """
    Determines the best available device for running PyTorch models.
    Returns:
        torch.device: CUDA when available, otherwise CPU.
    """
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")

@st.cache_resource(show_spinner=False)
def load_model():
    """
    Loads and caches the Salesforce BLIP processor and model from Hugging Face.
    Using cached resources keeps the model loaded in memory across reruns.
    Returns:
        tuple: (processor, model) loaded onto the appropriate device.
    """
    device = get_device()
    processor = BlipProcessor.from_pretrained(MODEL_ID)
    model = BlipForConditionalGeneration.from_pretrained(MODEL_ID)
    model.to(device)
    if device.type == "cuda":
        model = model.half()
    model.eval()
    return processor, model

def generate_image_caption(image: Image.Image, processor: BlipProcessor, model: BlipForConditionalGeneration) -> str:
    """
    Generates a caption for the provided PIL Image using the BLIP model.
    """
    device = next(model.parameters()).device
    dtype = torch.float16 if device.type == "cuda" else torch.float32

    inputs = processor(images=image, return_tensors="pt").to(device, dtype=dtype)

    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=40,
            num_beams=3,
            length_penalty=1.0,
            repetition_penalty=1.1,
            early_stopping=True,
        )

    raw_caption = processor.decode(output_ids[0], skip_special_tokens=True)
    clean_caption = raw_caption.strip()
    if clean_caption:
        clean_caption = clean_caption[0].upper() + clean_caption[1:]
    return clean_caption

@st.cache_data(show_spinner=False)
def generate_cached_caption(image_bytes: bytes) -> str:
    """
    Generates a caption for an image byte sequence and caches results for repeated inputs.
    """
    processor, model = load_model()
    with io.BytesIO(image_bytes) as image_buffer:
        image = Image.open(image_buffer).convert("RGB")
        return generate_image_caption(image, processor, model)
