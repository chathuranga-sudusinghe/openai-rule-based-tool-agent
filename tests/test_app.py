import app


def test_keyboard_interrupt_exits_cleanly(monkeypatch, capsys):
    monkeypatch.setattr(app, "OpenAILLM", lambda: object())
    monkeypatch.setattr(app, "SimpleChatAgent", lambda llm: object())

    def interrupt(_prompt):
        raise KeyboardInterrupt

    monkeypatch.setattr("builtins.input", interrupt)

    app.main()

    assert "Agent: Goodbye!" in capsys.readouterr().out
