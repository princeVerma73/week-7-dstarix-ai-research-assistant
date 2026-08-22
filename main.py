from app.graph import graph

def main():
    question = input("Research Question: ")

    result = graph.invoke({
        "user_query": question
    })

    print("\nAI Research Assistant:")
    print(result["final_summary"])

if __name__ == "__main__":
    main()