from app.graph import graph

def main():
    question = input("Research Question: ")

    result = graph.invoke({
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    })

    print("\nAI Research Assistant:")
    print(result["messages"][-1].content)

if __name__ == "__main__":
    main()