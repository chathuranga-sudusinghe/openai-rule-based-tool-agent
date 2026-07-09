from datetime import datetime


def calculator(expression: str) -> str:
    """
    Simple safe calculator for learning purpose.
    Supports only numbers and basic math operators.
    """
    try:
        allowed_chars = "0123456789+-*/(). "
        if not all(char in allowed_chars for char in expression):
            return "Invalid calculator expression."

        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Calculator error: {e}"


def get_current_time() -> str:
    """Return current local date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_project_info() -> str:
    """Return basic project information."""
    return (
        "This is a simple Agentic AI chat system. "
        "It uses an OpenAI LLM and simple tools such as calculator, time, and project info."
    )
