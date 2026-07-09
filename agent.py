from tools import calculator, get_current_time, get_project_info


class SimpleChatAgent:
    def __init__(self, llm):
        self.llm = llm

    def run(self, user_message: str) -> str:
        message = user_message.lower().strip()

        # Rule-based tool selection for beginner learning
        if "time" in message or "date" in message:
            tool_result = get_current_time()
            return f"Tool used: get_current_time\nAnswer: {tool_result}"

        if "project" in message or "agent info" in message:
            tool_result = get_project_info()
            return f"Tool used: get_project_info\nAnswer: {tool_result}"

        if any(op in message for op in ["+", "-", "*", "/"]):
            tool_result = calculator(user_message)
            return f"Tool used: calculator\nAnswer: {tool_result}"

        # If no tool is needed, use LLM
        return self.llm.generate(user_message)
