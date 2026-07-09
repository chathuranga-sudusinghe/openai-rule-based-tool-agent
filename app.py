from agent import SimpleChatAgent
from llm import OpenAILLM


def main():
    print("Starting Simple OpenAI Chat Agent...")
    print("Type 'exit' to stop.\\n")

    llm = OpenAILLM()
    agent = SimpleChatAgent(llm)

    while True:
        user_message = input("You: ")

        if user_message.lower().strip() in ["exit", "quit"]:
            print("Agent: Goodbye!")
            break

        response = agent.run(user_message)
        print(f"Agent: {response}\\n")


if __name__ == "__main__":
    main()
