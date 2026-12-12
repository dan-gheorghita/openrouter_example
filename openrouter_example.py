import os
from pathlib import Path
from dotenv import load_dotenv
from openrouter import OpenRouter

# Path to the .env file one folder above this script
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("OPENROUTER_API_KEY")
print("Key found:", api_key is not None)

with OpenRouter(api_key=api_key) as client:
    response = client.chat.send(
        model="nvidia/nemotron-3.5-lightning:free",
        messages=[{"role": "user", "content": "Say hello."}],
        stream=False,
    )
    print(response.choices[0].message.content)