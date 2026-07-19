import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


class OpenAILLM:
    def __init__(self):
        self.client = OpenAI()
        self.model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    def generate(self, user_message: str, chat_history=None) -> str:
        if chat_history is None:
            chat_history = []

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful beginner-friendly Agentic AI assistant. "
                    "Explain clearly and simply."
                ),
            }
        ]

        messages.extend(chat_history)

        messages.append(
            {
                "role": "user",
                "content": user_message,
            }
        )

        response = self.client.responses.create(
            model=self.model,
            input=messages,
        )

        return response.output_text
