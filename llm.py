import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


class OpenAILLM:
    def __init__(self):
        self.client = OpenAI()
        self.model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    def generate(self, user_message: str) -> str:
        response = self.client.responses.create(
            model=self.model,
            input=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful beginner-friendly Agentic AI assistant. "
                        "Explain clearly and simply."
                    ),
                },
                {
                    "role": "user",
                    "content": user_message,
                },
            ],
        )

        return response.output_text
