"""
First Non-Repeating Character
Return the index of the first character that appears exactly once, or -1

Brute force: for each index, scan the string to count occurrences, O(n^2) time, O(1) space.
Better: hash map of char -> frequency, then scan string for count == 1, O(n) time, O(k) space.
Pattern: frequency hash map + ordered scan.
"""

def first_non_repeating_char(text):
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1

    for i, ch in enumerate(text):
        if counts[ch] == 1:
            return i
    return -1


if __name__ == "__main__":
    assert first_non_repeating_char("leetcode") == 0
    assert first_non_repeating_char("loveleetcode") == 2
    assert first_non_repeating_char("aabb") == -1
    assert first_non_repeating_char("") == -1
    print("all tests passed.")