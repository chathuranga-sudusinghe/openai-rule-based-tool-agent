import agent as agent_module
from agent import SimpleChatAgent


class FakeLLM:
    def __init__(self, response="LLM response"):
        self.response = response
        self.calls = []

    def generate(self, message, chat_history):
        self.calls.append((message, list(chat_history)))
        return self.response


def test_routes_whole_time_word_to_time_tool(monkeypatch):
    monkeypatch.setattr(agent_module, "get_current_time", lambda: "fixed time")
    llm = FakeLLM()

    response = SimpleChatAgent(llm).run("What is the time?")

    assert response == "Tool used: get_current_time\nAnswer: fixed time"
    assert llm.calls == []


def test_routes_arithmetic_expression_to_calculator():
    llm = FakeLLM()

    response = SimpleChatAgent(llm).run("2 + 3 * 4")

    assert response == "Tool used: calculator\nAnswer: 14"
    assert llm.calls == []


def test_routes_project_request_to_project_tool():
    llm = FakeLLM()

    response = SimpleChatAgent(llm).run("Show agent info")

    assert response.startswith("Tool used: get_project_info\nAnswer: ")
    assert llm.calls == []


def test_does_not_route_keywords_inside_other_words():
    llm = FakeLLM()
    chat_agent = SimpleChatAgent(llm)

    assert chat_agent.run("Update my timeline") == "LLM response"
    assert len(llm.calls) == 1


def test_does_not_route_punctuation_in_regular_text_as_arithmetic():
    llm = FakeLLM()
    chat_agent = SimpleChatAgent(llm)

    assert chat_agent.run("Compare client-server options") == "LLM response"
    assert len(llm.calls) == 1
