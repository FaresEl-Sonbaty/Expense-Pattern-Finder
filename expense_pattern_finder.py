import argparse, csv
from collections import defaultdict

def summarize(path):
    totals = defaultdict(float)
    largest = {"amount": -1.0, "note": ""}
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            amount = float(row["amount"])
            totals[row["category"]] += amount
            if amount > largest["amount"]:
                largest = {"amount": amount, "note": row["note"], "category": row["category"]}
    top_category = max(totals, key=totals.get)
    return {"total": sum(totals.values()), "top_category": top_category, "largest": largest, "totals": dict(totals)}

def main():
    parser = argparse.ArgumentParser(description="Summarize expenses by category.")
    parser.add_argument("csv_path")
    args = parser.parse_args()
    result = summarize(args.csv_path)
    print(f"Total: {result['total']:.2f} | Top category: {result['top_category']} | Largest purchase: {result['largest']['note']}")

if __name__ == "__main__":
    main()
