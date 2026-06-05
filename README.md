# Expense-Pattern-Finder

Command-line expense summary that groups spending by category and shows the largest single purchase.

## Features

- Reads a small local data file.
- Prints a useful summary in the terminal.
- Keeps the code in one main script so it is easy to inspect.
- Includes a tiny test runner for the important behavior.

## Installation

1. Install Python 3.10 or newer.
2. Clone this repository.
3. Run the command from the project folder.

No external packages are required.

## Usage

```bash
python expense_pattern_finder.py data/expenses.csv
```

## Example

```text
Total: 600.00 | Top category: Books | Largest purchase: textbook
```

## Notes

This is deliberately simple, but it practices grouping and ranking: two operations that appear constantly in data analysis.

## Quick test

```bash
python tests/run_tests.py
```
