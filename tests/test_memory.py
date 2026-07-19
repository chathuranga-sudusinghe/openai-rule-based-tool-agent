from agent import SimpleChatAgent


class FakeLLM:
    def generate(self, message, chat_history):
        return "LLM answer"


def test_tool_response_updates_memory_in_role_order():
    chat_agent = SimpleChatAgent(FakeLLM())

    response = chat_agent.run("6 / 2")

    assert chat_agent.chat_history == [
        {"role": "user", "content": "6 / 2"},
        {"role": "assistant", "content": response},
    ]


def test_llm_response_updates_memory_for_the_next_turn():
    chat_agent = SimpleChatAgent(FakeLLM())

    first_response = chat_agent.run("Hello")
    second_response = chat_agent.run("Tell me more")

    assert first_response == "LLM answer"
    assert second_response == "LLM answer"
    assert chat_agent.chat_history == [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "LLM answer"},
        {"role": "user", "content": "Tell me more"},
        {"role": "assistant", "content": "LLM answer"},
    ]
