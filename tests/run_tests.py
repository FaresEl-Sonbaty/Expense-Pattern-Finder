import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from expense_pattern_finder import summarize
result = summarize(Path(__file__).resolve().parents[1] / "data" / "expenses.csv")
assert result["total"] == 600
assert result["top_category"] == "Books"
print("2 checks passed")
