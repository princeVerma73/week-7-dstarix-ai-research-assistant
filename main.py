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
        "processed_information": "",
        "final_summary": "",
    })

    print("\n" + "=" * 60)
    print("AI RESEARCH ASSISTANT")
    print("=" * 60)

    print("\nFinal Summary:")
    print(result["final_summary"])

if __name__ == "__main__":
    main()