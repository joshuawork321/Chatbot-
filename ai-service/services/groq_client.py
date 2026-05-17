import os
import time
import logging
from groq import Groq

logger = logging.getLogger(__name__)

class GroqClientService:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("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"))
        self.model = "llama-3.3-70b-versatile"

    def generate_response(self, prompt, temperature=0.3):
        retries = 3

        for attempt in range(retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=temperature,
                    max_tokens=500
                )

                return {
                    "success": True,
                    "response": response.choices[0].message.content,
                    "is_fallback": False
                }

            except Exception as e:
                logger.error(f"Groq Error Attempt {attempt + 1}: {str(e)}")
                time.sleep(2)

        return {
            "success": False,
            "response": "AI service temporarily unavailable.",
            "is_fallback": True
        }