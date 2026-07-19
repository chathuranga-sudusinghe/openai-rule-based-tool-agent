import agent as agent_module
from agent import SimpleChatAgent


class RecordingLLM:
    def __init__(self, response="fallback response", error=None):
        self.response = response
        self.error = error
        self.calls = []

    def generate(self, message, chat_history):
        self.calls.append((message, list(chat_history)))
        if self.error:
            raise self.error
        return self.response


def test_plain_message_uses_llm_fallback_with_existing_history():
    llm = RecordingLLM()
    chat_agent = SimpleChatAgent(llm)
    chat_agent.chat_history = [
        {"role": "user", "content": "Earlier question"},
        {"role": "assistant", "content": "Earlier answer"},
    ]

    response = chat_agent.run("Explain agents simply")

    assert response == "fallback response"
    assert llm.calls == [("Explain agents simply", chat_agent.chat_history[:2])]


def test_empty_input_is_handled_without_calling_llm():
    llm = RecordingLLM()
    chat_agent = SimpleChatAgent(llm)

    assert chat_agent.run("   ") == "Please enter a message."
    assert llm.calls == []
    assert chat_agent.chat_history == []


def test_api_error_returns_safe_message_without_updating_memory(monkeypatch):
    class FakeAPIError(Exception):
        pass

    monkeypatch.setattr(agent_module, "APIError", FakeAPIError)
    chat_agent = SimpleChatAgent(RecordingLLM(error=FakeAPIError("secret details")))

    response = chat_agent.run("Use the fallback")

    assert response == "The OpenAI API request failed. Please try again."
    assert chat_agent.chat_history == []


def test_unexpected_error_returns_safe_message_without_updating_memory():
    chat_agent = SimpleChatAgent(RecordingLLM(error=RuntimeError("secret details")))

    response = chat_agent.run("Use the fallback")

    assert response == "An unexpected error occurred. Please try again."
    assert chat_agent.chat_history == []
