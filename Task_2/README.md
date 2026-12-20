# Dynamic Search Algorithms in Python

An interactive console program that compares **Linear Search** and **Binary Search**. You build your own list, search it with both algorithms, watch each step, and benchmark them on large lists.

## Requirements

- Python 3.8 or newer
- No third-party packages (uses only the standard library: `time`, `random`, `math`)

## How to Run

```bash
python main.py
```

On Windows, you can also run it with `py main.py`.

## Main Menu

```
1 → Manage List         (add / remove / generate)
2 → Search              (run Linear & Binary)
3 → Toggle Trace        (show/hide step-by-step)
4 → Performance Benchmark
5 → Exit
```

The status line above the menu shows the current list size and whether trace mode is on.

### 1 → Manage List

| Key | Action |
|-----|--------|
| `a` | Add one or more values, separated by spaces. Each token is stored as an int, a float, or a string, in that order of preference. |
| `r` | Remove the first occurrence of a value. |
| `d` | Delete the item at a given index. |
| `c` | Clear the whole list (asks for confirmation). |
| `g` | Generate 1–50 random integers within a min/max range (defaults 1 and 100). |
| `s` | Sort the list in ascending order. Mixed types cannot be sorted. |
| `b` | Return to the main menu. |

### 2 → Search

- If the list is empty, the program prints a warning and returns to the main menu.
- Otherwise, choose `s` to start searching or `b` to go back to the main menu.
- Enter a value to search for. Both algorithms run and the result is shown:
  - **Linear Search** scans the list from left to right and reports the index in the list as it is.
  - **Binary Search** runs on a sorted copy of the list, so its index refers to the sorted order.
- After each search, choose `r` to search again or `b` to return to the main menu.

### 3 → Toggle Trace

When trace mode is **ON**, every comparison is printed step by step for both algorithms. Trace output can be long on big lists, so it is best turned on for small examples.

### 4 → Performance Benchmark

Times both algorithms on list sizes you choose (default: `1000 10000 100000 500000`). Each size is run 30 times with the target set to the last element, which is the worst case for Linear Search. The table shows average time per run, speedup, and step counts.

## Algorithms

| Algorithm | Requirement | Best | Average | Worst |
|-----------|-------------|------|---------|-------|
| Linear Search | None | O(1) | O(n) | O(n) |
| Binary Search | Sorted data | O(1) | O(log n) | O(log n) |

Binary Search is much faster on large sorted data. For small or unsorted lists, Linear Search is perfectly fine.

## Project Structure

```
Task_2/
├── main.py     # All code: algorithms, list manager, search, benchmark, menu
└── README.md   # This file
```

## Notes

- Input is read from the keyboard, so the program is designed for interactive use.
- Pressing `Ctrl+C` at any prompt stops the program.
