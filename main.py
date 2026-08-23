from app.graph import graph

def main():
    question = input("Research Question: ")

    result = graph.invoke({
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "research_results": [],
        "processed_information": "",
        "final_summary": "",
    })

    # Temporary debug output
    print("\nOptimized Search Query:")
    print(result["search_query"])

    print("\n" + "=" * 60)
    print("AI RESEARCH ASSISTANT")
    print("=" * 60)

    print("\nFinal Summary:")
    print(result["final_summary"])

    if result["research_results"]:
        print("\nSources:")

        for index, source in enumerate(
            result["research_results"],
            start=1
        ):
            print(f"{index}. {source['title']}")
            print(f"   {source['url']}")

if __name__ == "__main__":
    main()