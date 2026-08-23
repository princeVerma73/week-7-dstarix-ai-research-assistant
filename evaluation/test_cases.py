TEST_CASES = [
    {
        "name": "Basic research result processing",
        "tool_result": [
            {
                "title": "RAG Overview",
                "content": "RAG combines retrieval with generation.",
                "url": "https://example.com/rag"
            }
        ],
        "expected_title": "RAG Overview"
    },
    {
        "name": "Multiple source processing",
        "tool_result": [
            {
                "title": "Source One",
                "content": "Information from source one.",
                "url": "https://example.com/one"
            },
            {
                "title": "Source Two",
                "content": "Information from source two.",
                "url": "https://example.com/two"
            }
        ],
        "expected_title": "Source One"
    },
    {
        "name": "Empty research handling",
        "tool_result": [],
        "expected_title": None
    }
]