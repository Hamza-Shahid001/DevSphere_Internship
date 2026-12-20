"""
Search Algorithms in Python — DYNAMIC VERSION
Topic : Search Algorithms
Covers: Linear Search & Binary Search
        — user builds their own list, adds/removes items, searches live,
          toggles step-by-step trace, and runs a performance comparison.
"""

import time
import random
import math


# ══════════════════════════════════════════════════════════════════
#  CORE ALGORITHMS
# ══════════════════════════════════════════════════════════════════

def linear_search(arr: list, target, trace: bool = False):
    """
    Scan every element left-to-right.
    Returns (index, steps).  index = -1 if not found.
    """
    steps = 0
    for index, value in enumerate(arr):
        steps += 1
        if trace:
            print(f"    Step {steps:>3}: index {index} → {value!r}", end="")
        if value == target:
            if trace:
                print("  ✅ FOUND!")
            return index, steps
        if trace:
            print("  ✗")
    return -1, steps


def binary_search(arr: list, target, trace: bool = False):
    """
    Divide-and-conquer on a SORTED list.
    Returns (index, steps).  index = -1 if not found.
    Internally sorts a copy so the caller's list is unchanged.
    """
    if not arr:
        return -1, 0

    # Binary search needs a sorted copy; we also keep an index map
    # so we can report the position in the ORIGINAL sorted list.
    sorted_arr = sorted(arr)
    low, high  = 0, len(sorted_arr) - 1
    steps      = 0

    while low <= high:
        steps += 1
        mid     = (low + high) // 2
        mid_val = sorted_arr[mid]

        if trace:
            window = sorted_arr[low: high + 1]
            print(f"    Step {steps}: window{window}")
            print(f"            low={low}  mid={mid}  high={high}  "
                  f"→ arr[mid]={mid_val!r}", end="")

        if mid_val == target:
            if trace:
                print("  ✅ FOUND!")
            return mid, steps
        elif mid_val < target:
            if trace:
                print("  → LARGER  → search RIGHT")
            low = mid + 1
        else:
            if trace:
                print("  → SMALLER → search LEFT")
            high = mid - 1

    return -1, steps


# ══════════════════════════════════════════════════════════════════
#  DISPLAY HELPERS
# ══════════════════════════════════════════════════════════════════

def separator(char="─", width=62):
    print(char * width)

def header(title: str):
    separator("═")
    print(f"  {title}")
    separator("═")

def show_list(lst: list, label: str = "Current list"):
    if not lst:
        print(f"  {label}: (empty)")
    else:
        indexed = "  " + "  ".join(f"[{i}]{v!r}" for i, v in enumerate(lst))
        print(f"  {label} ({len(lst)} item{'s' if len(lst)!=1 else ''}):")
        print(indexed)

def show_result(target, l_idx, l_steps, b_idx, b_steps, arr_len: int):
    separator()
    if l_idx != -1:
        print(f"  ✅  '{target}' FOUND")
        print(f"      Linear  → index {l_idx}  ({l_steps} step{'s' if l_steps!=1 else ''})")
        print(f"      Binary  → index {b_idx} in sorted copy  ({b_steps} step{'s' if b_steps!=1 else ''})")
    else:
        print(f"  ❌  '{target}' NOT found")
        print(f"      Linear  → {l_steps} step{'s' if l_steps!=1 else ''} (checked every element)")
        print(f"      Binary  → {b_steps} step{'s' if b_steps!=1 else ''} (checked log₂ windows)")
    # Theoretical worst-case reminder
    theory_b = math.ceil(math.log2(arr_len)) if arr_len > 0 else 0
    print(f"\n  ℹ  List size n={arr_len}  |  "
          f"Linear worst={arr_len}  |  Binary worst≈{theory_b}")
    separator()


# ══════════════════════════════════════════════════════════════════
#  LIST MANAGEMENT
# ══════════════════════════════════════════════════════════════════

def build_list_menu(user_list: list) -> list:
    """Sub-menu to add, remove, clear, or generate list items."""
    header("LIST MANAGER")

    while True:
        show_list(user_list)
        print("""
  ┌─────────────────────────────────────────────────────┐
  │  a → Add item(s)       r → Remove by value         │
  │  d → Delete by index   c → Clear entire list       │
  │  g → Generate random   s → Sort the list           │
  │  b → Back to main menu                             │
  └─────────────────────────────────────────────────────┘""")
        cmd = input("  Choice: ").strip().lower()

        # ── Add ──
        if cmd == "a":
            raw = input("  Enter value(s) separated by spaces: ").strip()
            if not raw:
                print("  ⚠  Nothing entered.\n")
                continue
            added = []
            for token in raw.split():
                # Try int → float → string
                try:
                    val = int(token)
                except ValueError:
                    try:
                        val = float(token)
                    except ValueError:
                        val = token
                user_list.append(val)
                added.append(val)
            print(f"  ✅  Added: {added}\n")

        # ── Remove by value ──
        elif cmd == "r":
            raw = input("  Enter value to remove: ").strip()
            # Try matching as int/float first, then string
            for cast in (int, float, str):
                try:
                    val = cast(raw)
                    if val in user_list:
                        user_list.remove(val)
                        print(f"  ✅  Removed first occurrence of '{val}'.\n")
                        break
                except (ValueError, TypeError):
                    continue
            else:
                print(f"  ⚠  '{raw}' not found in list.\n")

        # ── Delete by index ──
        elif cmd == "d":
            raw = input("  Enter index to delete: ").strip()
            try:
                idx = int(raw)
                removed = user_list.pop(idx)
                print(f"  ✅  Removed index {idx} → '{removed}'.\n")
            except (ValueError, IndexError):
                print(f"  ⚠  Invalid index. List has {len(user_list)} item(s) "
                      f"(indices 0–{len(user_list)-1}).\n")

        # ── Clear ──
        elif cmd == "c":
            confirm = input("  Clear entire list? (yes/no): ").strip().lower()
            if confirm in ("yes", "y"):
                user_list.clear()
                print("  ✅  List cleared.\n")

        # ── Generate random ──
        elif cmd == "g":
            raw = input("  How many random integers to add? (1–50): ").strip()
            try:
                count = int(raw)
                if not 1 <= count <= 50:
                    raise ValueError
                lo_raw = input("  Minimum value [default 1]: ").strip() or "1"
                hi_raw = input("  Maximum value [default 100]: ").strip() or "100"
                lo, hi = int(lo_raw), int(hi_raw)
                if lo >= hi:
                    print("  ⚠  Min must be less than Max.\n")
                    continue
                new_items = [random.randint(lo, hi) for _ in range(count)]
                user_list.extend(new_items)
                print(f"  ✅  Added {count} random integers: {new_items}\n")
            except ValueError:
                print("  ⚠  Invalid input.\n")

        # ── Sort ──
        elif cmd == "s":
            try:
                user_list.sort()
                print("  ✅  List sorted (ascending).\n")
            except TypeError:
                print("  ⚠  Cannot sort a mixed-type list. "
                      "Make sure all items are the same type.\n")

        # ── Back ──
        elif cmd == "b":
            break

        else:
            print("  ⚠  Unknown command.\n")

    return user_list


# ══════════════════════════════════════════════════════════════════
#  SEARCH SESSION
# ══════════════════════════════════════════════════════════════════

def search_session(user_list: list, trace_on: bool):
    """Let the user search their list repeatedly until they quit."""
    if not user_list:
        print("\n  ⚠  Your list is empty — please add items first.\n")
        return

    header("SEARCH")
    show_list(user_list)
    print(f"  Trace mode: {'ON' if trace_on else 'OFF'}  "
          f"(toggle with option 3 in the main menu)\n")

    # Search options: start searching, or go back without searching
    print("""
  ┌─────────────────────────────────────────────────────┐
  │  s → Start searching                                │
  │  b → Back to main menu                              │
  └─────────────────────────────────────────────────────┘""")
    while True:
        cmd = input("  Choice: ").strip().lower()
        if cmd in ("b", "back", "exit", "quit"):
            print("  ↩  Returning to main menu.\n")
            return
        if cmd == "s":
            break
        print("  ⚠  Unknown command.\n")

    while True:
        raw = input("  Enter value to search: ").strip()
        if not raw:
            continue

        # Smart type casting — match the same types stored in the list
        for cast in (int, float, str):
            try:
                target = cast(raw)
                break
            except ValueError:
                continue

        print()
        if trace_on:
            print("  ── LINEAR SEARCH ──")
        l_idx, l_steps = linear_search(user_list, target, trace=trace_on)

        if trace_on:
            print("\n  ── BINARY SEARCH (on sorted copy) ──")
        b_idx, b_steps = binary_search(user_list, target, trace=trace_on)

        if trace_on:
            print()

        show_result(target, l_idx, l_steps, b_idx, b_steps, len(user_list))
        print()

        # After each search: re-search or go back to the main menu
        print("""  ┌─────────────────────────────────────────────────────┐
  │  r → Search again                                   │
  │  b → Back to main menu                              │
  └─────────────────────────────────────────────────────┘""")
        while True:
            nxt = input("  Choice: ").strip().lower()
            if nxt == "r":
                print()
                break
            if nxt in ("b", "back", "exit", "quit"):
                print("  ↩  Returning to main menu.\n")
                return
            print("  ⚠  Unknown command.\n")


# ══════════════════════════════════════════════════════════════════
#  PERFORMANCE BENCHMARK
# ══════════════════════════════════════════════════════════════════

def performance_benchmark():
    """Time both algorithms on sizes the user chooses."""
    header("PERFORMANCE BENCHMARK")

    print("  Test sizes to benchmark.")
    raw = input("  Enter list sizes separated by spaces "
                "[default: 1000 10000 100000 500000]: ").strip()
    if raw:
        try:
            sizes = [int(x) for x in raw.split()]
            sizes = [s for s in sizes if 1 <= s <= 10_000_000]
            if not sizes:
                raise ValueError
        except ValueError:
            print("  ⚠  Invalid input — using defaults.\n")
            sizes = [1_000, 10_000, 100_000, 500_000]
    else:
        sizes = [1_000, 10_000, 100_000, 500_000]

    RUNS = 30
    print(f"\n  Running each algorithm {RUNS}× per size (worst-case: target = last element)\n")

    print(f"  {'List Size':>12}  {'Linear (ms)':>13}  {'Binary (ms)':>13}  "
          f"{'Speedup':>10}  {'Linear steps':>14}  {'Binary steps':>13}")
    separator()

    for n in sizes:
        data   = list(range(n))          # sorted [0 … n-1]
        target = n - 1                   # worst case: very last element

        t0 = time.perf_counter()
        for _ in range(RUNS):
            linear_search(data, target)
        linear_ms = (time.perf_counter() - t0) / RUNS * 1000

        t0 = time.perf_counter()
        for _ in range(RUNS):
            binary_search(data, target)
        binary_ms = (time.perf_counter() - t0) / RUNS * 1000

        speedup   = linear_ms / binary_ms if binary_ms > 0 else float("inf")
        l_steps   = n                              # worst-case linear = n steps
        b_steps   = math.ceil(math.log2(n))       # worst-case binary = ⌈log₂n⌉

        print(f"  {n:>12,}  {linear_ms:>13.4f}  {binary_ms:>13.4f}  "
              f"{speedup:>9.0f}×  {l_steps:>14,}  {b_steps:>13,}")

    print()
    print("  ⚡ Binary Search is drastically faster on large sorted data.")
    print("  📋 For small or unsorted lists, Linear Search is perfectly fine.\n")

    # Big-O table
    print("""  Big-O Summary:
  ┌──────────────────┬────────────┬────────────┬────────────┐
  │   Algorithm      │  Best      │  Average   │  Worst     │
  ├──────────────────┼────────────┼────────────┼────────────┤
  │  Linear Search   │   O(1)     │   O(n)     │   O(n)     │
  │  Binary Search   │   O(1)     │   O(log n) │   O(log n) │
  └──────────────────┴────────────┴────────────┴────────────┘
""")


# ══════════════════════════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════════════════════════

def main():
    user_list = []          # the user's dynamic list
    trace_on  = False       # step-by-step trace toggle

    print()
    separator("═")
    print("     🔍  DYNAMIC SEARCH ALGORITHMS — Python")
    print("          Linear Search  vs  Binary Search")
    separator("═")
    print("  Build your own list, then search it with both algorithms.")
    print("  Trace mode shows every comparison step-by-step.\n")

    while True:
        # Status line
        trace_label = "ON ✅" if trace_on else "OFF"
        list_label  = f"{len(user_list)} item(s)" if user_list else "empty"
        print(f"  List: [{list_label}]   Trace: {trace_label}")

        print("""
  ┌──────────────────────────────────────────────────────┐
  │  1 → Manage List       (add / remove / generate)    │
  │  2 → Search            (run Linear & Binary)        │
  │  3 → Toggle Trace      (show/hide step-by-step)     │
  │  4 → Performance Benchmark                          │
  │  5 → Exit                                           │
  └──────────────────────────────────────────────────────┘""")

        choice = input("  Choice: ").strip()

        if choice == "1":
            user_list = build_list_menu(user_list)

        elif choice == "2":
            search_session(user_list, trace_on)

        elif choice == "3":
            trace_on = not trace_on
            state = "ON ✅" if trace_on else "OFF"
            print(f"\n  Trace mode is now {state}\n")

        elif choice == "4":
            performance_benchmark()

        elif choice == "5":
            separator("═")
            print("  👋  Goodbye!")
            separator("═")
            break

        else:
            print("  ⚠  Invalid choice. Enter 1–5.\n")


if __name__ == "__main__":
    main()