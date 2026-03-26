import gdown
import os

# The RAW link you copied from GitHub
GITHUB_RAW_URL = 'https://raw.githubusercontent.com/Thilagapriy/True-Vision/main/backend/final_sota_model.pth'
MODEL_PATH = 'final_sota_model.pth'

def download_model():
    if not os.path.exists(MODEL_PATH):
        print("🚚 Fetching model from GitHub...")
        # gdown works for direct links if you pass the full URL
        gdown.download(GITHUB_RAW_URL, MODEL_PATH, quiet=False)
    else:
        print("✅ Model already exists locally.")

# Execute download before loading your ML classes
download_model()
