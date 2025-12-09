import re
import pandas as pd


def parse_test_cases_from_output(text: str):
    """
    Parses LLM response with test cases in markdown-like format.
    Handles variations like:
      **Test Case 1**
      Category: Positive
      Title: ...
      Pre-conditions: ...
      Test Steps:
        1. ...
      Expected Result:
        ...
    """
    # Split by test case blocks
    blocks = re.split(r"\*\*Test Case (\d+)\*\*", text)[1:]  # returns [case_num, block_text,...]

    test_cases = []

    for i in range(0, len(blocks), 2):
        case_num = blocks[i].strip()
        block = blocks[i + 1]

        # Extract fields more flexibly
        category = re.search(r"Category[:\*]*\s*(.*)", block)
        title = re.search(r"Title[:\*]*\s*(.*)", block)
        preconditions = re.search(r"Pre-conditions[:\*]*\s*(.*)", block)
        steps_block = re.search(r"Test Steps[:\*]*(.*?)(?=Expected Result|$)", block, re.S)
        expected_block = re.search(r"Expected Result[:\*]*\s*(.*)", block, re.S)

        steps = []
        if steps_block:
            steps = re.findall(r"\d+\.\s*(.*)", steps_block.group(1))

        test_cases.append({
            "Test Case Number": case_num,
            "Category": category.group(1).strip() if category else "",
            "Title": title.group(1).strip() if title else "",
            "Pre-conditions": preconditions.group(1).strip() if preconditions else "",
            "Steps": " | ".join(s.strip() for s in steps),
            "Expected Result": expected_block.group(1).strip() if expected_block else ""
        })

    return test_cases


def convert_to_csv(test_cases: list):
    """
    Converts list of test case dicts into CSV bytes for download.
    """
    df = pd.DataFrame(test_cases)
    return df.to_csv(index=False).encode("utf-8")