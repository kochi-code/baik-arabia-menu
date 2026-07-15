import os
from google import genai
from google.genai import types

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_images(
        model="imagen-4.0-generate-001",
        prompt="A simple test image of an apple",
        config=types.GenerateImagesConfig(number_of_images=1)
    )
    print("Success!")
except Exception as e:
    print(f"Error type: {type(e)}")
    print(f"Error: {e}")
