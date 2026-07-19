import re

from openai import APIError

from tools import calculator, get_current_time, get_project_info


_TIME_OR_DATE_PATTERN = re.compile(r"\b(?:time|date)\b", re.IGNORECASE)
_PROJECT_PATTERN = re.compile(r"\bproject\b|\bagent\s+info\b", re.IGNORECASE)
_CALCULATION_PATTERN = re.compile(r"[\d\s.+\-*/()]+")


def _is_calculation(message: str) -> bool:
    return bool(
        _CALCULATION_PATTERN.fullmatch(message)
        and any(char.isdigit() for char in message)
        and any(operator in message for operator in "+-*/")
    )


class SimpleChatAgent:
    def __init__(self, llm):
        self.llm = llm
        self.chat_history = []

    def run(self, user_message: str) -> str:
        message = user_message.strip()

        if not message:
            return "Please enter a message."

        try:
            response = self._create_response(message)
        except APIError:
            return "The OpenAI API request failed. Please try again."
        except Exception:
            return "An unexpected error occurred. Please try again."

        self._save_to_memory(message, response)
        return response

    def _create_response(self, message: str) -> str:
        if _TIME_OR_DATE_PATTERN.search(message):
            tool_result = get_current_time()
            return f"Tool used: get_current_time\nAnswer: {tool_result}"

        if _PROJECT_PATTERN.search(message):
            tool_result = get_project_info()
            return f"Tool used: get_project_info\nAnswer: {tool_result}"

        if _is_calculation(message):
            tool_result = calculator(message)
            return f"Tool used: calculator\nAnswer: {tool_result}"

        return self.llm.generate(message, self.chat_history)

    def _save_to_memory(self, user_message: str, assistant_response: str) -> None:
        self.chat_history.append(
            {
                "role": "user",
                "content": user_message,
            }
        )

        self.chat_history.append(
            {
                "role": "assistant",
                "content": assistant_response,
            }
        )
