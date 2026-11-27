"""
Two sum
Return the indices of two numbers that add up to target.

Brute force: nested loops checking every pair, O(n^2) time, O(1) space.
Better: hash map of value -> index, O(n) time, O(n) space.
Pattern: hash map ("have I seen the complement I need?").
"""

def two_sum(arr, target):
    seen = {}
    for i, num in enumerate(arr):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([1, 4, 6, 7], 9) is None
    print("all tests passed.")