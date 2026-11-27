"""
Contains duplicate
Given an integer array, returns True fi any value appears at least twice.

Brute-force: nested loops, O(n^2) time, O(1) space
Better: hash set tracking seen values, O(n) time, O(n) space.
Pattern: hash set ("have I seen this value?").
"""


def contains_duplicate(arr):
    seen = set()
    for i in arr:
        if i in seen:
            return True
        seen.add(i)
    return False


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([]) is False
    print("all tests passed.")