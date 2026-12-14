
import time
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_ai_response(prompt):

    max_attempts = 3

    for attempt in range(max_attempts):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config={
                    "http_options": {
                        "timeout": 60000
                    }
                }
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response")

            return response.text

        except Exception as e:

            error_message = str(e).upper()

            temporary_errors = [
                "503",
                "UNAVAILABLE",
                "429",
                "RESOURCE_EXHAUSTED",
                "500",
                "INTERNAL"
            ]

            is_temporary = any(
                error in error_message
                for error in temporary_errors
            )

            if is_temporary and attempt < max_attempts - 1:
                wait_time = 2 ** (attempt + 1)
                print(
                    f"Gemini temporarily unavailable. "
                    f"Retrying in {wait_time} seconds..."
                )
                time.sleep(wait_time)
            else:
                raise RuntimeError(
                    f"Gemini API failed: {str(e)}"
                )
