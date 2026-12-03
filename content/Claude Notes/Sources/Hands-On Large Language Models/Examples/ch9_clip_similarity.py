"""
Chapter 9 worked example: embed an image and a caption with CLIP, then
score their similarity. Matches the book's OpenCLIP walkthrough, using the
openai/clip-vit-base-patch32 checkpoint through Hugging Face Transformers.
Requires: pip install transformers torch pillow requests
"""
import requests
import torch
from io import BytesIO
from PIL import Image
from transformers import CLIPModel, CLIPProcessor

MODEL_ID = "openai/clip-vit-base-patch32"


def load_image(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return Image.open(BytesIO(response.content)).convert("RGB")


def clip_similarity(image, caption):
    model = CLIPModel.from_pretrained(MODEL_ID)
    processor = CLIPProcessor.from_pretrained(MODEL_ID)

    text_inputs = processor(text=[caption], return_tensors="pt", padding=True)
    image_inputs = processor(images=image, return_tensors="pt")

    with torch.no_grad():
        text_embedding = model.get_text_features(**text_inputs)
        image_embedding = model.get_image_features(**image_inputs)

    text_embedding = text_embedding / text_embedding.norm(dim=-1, keepdim=True)
    image_embedding = image_embedding / image_embedding.norm(dim=-1, keepdim=True)
    return float((text_embedding @ image_embedding.T).item())


if __name__ == "__main__":
    puppy_url = (
        "https://raw.githubusercontent.com/HandsOnLLM/"
        "Hands-On-Large-Language-Models/main/chapter09/images/puppy.png"
    )
    image = load_image(puppy_url)
    score = clip_similarity(image, "a puppy playing in the snow")
    print("Similarity score:", score)
    assert -1.0 <= score <= 1.0
