import pandas as pd
import re


def convert_text_to_csv(generated_text: str):
    """
    Convert the raw test case text returned by the LLM into
    a DataFrame + CSV string.
    """

    # Regex pattern to capture:
    # Test Case 1: Title
    # Steps...
    # Expected Result: ...
    pattern = r"Test Case\s*(\d+):\s*(.*?)\n(.*?)Expected Result:\s*(.*?)\n"
    matches = re.findall(pattern, generated_text, flags=re.DOTALL)

    rows = []
    for case_num, title, steps_block, expected in matches:
        # Clean steps
        steps = [
            s.strip()
            for s in steps_block.split("\n")
            if s.strip() and not s.lower().startswith("test case")
        ]
        step_line = " | ".join(steps)

        rows.append({
            "Test Case #": case_num,
            "Title": title.strip(),
            "Steps": step_line,
            "Expected Result": expected.strip(),
        })

    df = pd.DataFrame(rows)
    csv_string = df.to_csv(index=False)

    return df, csv_string