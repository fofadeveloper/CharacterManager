import json
import os


# ساخت مسیر کامل به فایل characters.json
DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "characters.json")
# این مسیر باعث می شود حتی اگر از فولدر دیگری اجرا کنی، برنامه درست کار کند


def load_characters():
    """Load character list from JSON file."""
    # خواندن اطلاعات فایل JSON
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_characters(characters):
    """Save list of characters to JSON file."""
    # ذخیره لیست در فایل JSON
    with open(DATA_FILE, 'w') as f:
        json.dump(characters, f, indent=2)
