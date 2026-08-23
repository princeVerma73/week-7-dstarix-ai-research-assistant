from app.graph import graph

def main():
    thread_id = "research-session-1"

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    print("=" * 60)
    print("AI RESEARCH ASSISTANT")
    print("=" * 60)
    print("Type 'exit' to end the conversation.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("\nGoodbye!")
            break

        if not question:
            continue

        result = graph.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    },
    config=config
)
        # print("\nOptimized Search Query:")
        # print(result["search_query"])
        print("\nAI Research Assistant:")
        print(result["final_summary"])

        if result["research_results"]:
            print("\nSources:")

            for index, source in enumerate(
                result["research_results"],
                start=1
            ):
                print(f"{index}. {source['title']}")
                print(f"   {source['url']}")

        print()

if __name__ == "__main__":
    main()