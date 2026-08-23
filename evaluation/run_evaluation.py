import json

from evaluation.test_cases import TEST_CASES
from app.nodes import process_research_node


def run_test(test_case):
    tool_message = type(
        "ToolMessage",
        (),
        {
            "type": "tool",
            "content": json.dumps(test_case["tool_result"])
        }
    )()

    state = {
        "messages": [tool_message],
        "research_results": [],
        "processed_information": "",
        "final_summary": ""
    }

    result = process_research_node(state)

    expected_title = test_case["expected_title"]

    if expected_title is None:
        passed = (
            result["research_results"] == []
            and "No useful research" in result["processed_information"]
        )
    else:
        passed = (
            len(result["research_results"]) > 0
            and expected_title in result["processed_information"]
        )

    return passed


def main():
    passed_count = 0

    print("=" * 60)
    print("AI RESEARCH ASSISTANT - EVALUATION")
    print("=" * 60)

    for test in TEST_CASES:
        passed = run_test(test)

        status = "PASS" if passed else "FAIL"

        print(f"{status}: {test['name']}")

        if passed:
            passed_count += 1

    total = len(TEST_CASES)

    print("\n" + "=" * 60)
    print(f"Result: {passed_count}/{total} tests passed")
    print("=" * 60)


if __name__ == "__main__":
    main()