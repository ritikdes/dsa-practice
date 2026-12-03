"""
Remove Duplicates from a sorted list(in place)
Given a sorted list, modify it in place so each value appears once, and return the new length. The first k positions should hold the unique values.

Brute force / extra-list approach: collect seen/unique values in a new list or set
and copy back, O(n) time, O(n) extra space.
Slow/fast two-pointer approach (used): fast scans from index 1; slow marks the
next write slot for a new unique value compared against items[slow - 1],
O(n) time, O(1) extra space.
Why sorted matters: equal elements sit next to each other, so once fast passes
a value, that value will not appear again later in the list.
Pattern: two pointers (same direction, slow and fast).
"""


def remove_duplicates(items):
    if not items:
        return 0
    
    slow = 1
    for fast in range(1, len(items)):
        if items[fast] != items[slow - 1]:
            items[slow] = items[fast]
            slow += 1
        
    return slow

if __name__ == "__main__":
    a = []
    b = [1, 1, 2]
    c = [0, 0, 1, 1, 1, 2, 2, 3]
    d = [5]

    assert remove_duplicates(a) == 0 and a == []
    assert remove_duplicates(b) == 2 and b[:2] == [1, 2]
    assert remove_duplicates(c) == 4 and c[:4] == [0, 1, 2, 3]
    assert remove_duplicates(d) == 1 and d[:1] == [5]

    print("all tests passed.")