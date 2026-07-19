from agent import SimpleChatAgent
from llm import OpenAILLM
from tools import PROJECT_TITLE


def main():
    print(PROJECT_TITLE)
    print("Type 'exit' to stop.\n")

    llm = OpenAILLM()
    agent = SimpleChatAgent(llm)

    while True:
        try:
            user_message = input("You: ")
        except KeyboardInterrupt:
            print("\nAgent: Goodbye!")
            break

        if user_message.lower().strip() in ["exit", "quit"]:
            print("Agent: Goodbye!")
            break

        try:
            response = agent.run(user_message)
        except KeyboardInterrupt:
            print("\nAgent: Goodbye!")
            break
        print(f"Agent: {response}\n")


if __name__ == "__main__":
    main()
