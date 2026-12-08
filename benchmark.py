"""Small deterministic benchmark for the included sample datasets.
Requires OPENAI_API_KEY. The reference answers below are intentionally simple.
"""
import os
import pandas as pd
from dotenv import load_dotenv
from app.data_loader import load_sample_csv
from app.agent import answer_question

load_dotenv()
CASES = [
    ("sales.csv", "What is the total sales?", 543500),
    ("employees.csv", "What is the average annual salary?", 709000),
    ("customers.csv", "How many customers are there?", 10),
]

def main():
    correct = 0
    rows = []
    for dataset, question, expected in CASES:
        df = load_sample_csv(dataset)
        result = answer_question(question, df=df)
        value = None
        if result["data"] is not None and not result["data"].empty:
            value = pd.to_numeric(result["data"].iloc[:, 0], errors="coerce").iloc[0]
        ok = value is not None and abs(float(value) - expected) < 0.01
        correct += int(ok)
        rows.append({"dataset": dataset, "question": question,
                     "expected": expected, "actual": value, "correct": ok})
    print(pd.DataFrame(rows).to_string(index=False))
    print(f"Accuracy: {correct}/{len(CASES)} = {correct/len(CASES):.1%}")

if __name__ == "__main__":
    main()
