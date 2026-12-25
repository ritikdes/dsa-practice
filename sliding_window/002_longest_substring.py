"""
Longest Substring with at most k distinct characters
Return the length of the longest substring that has at most k different characters.

Brute force: check every substring s[i:j + 1] and count distinct characters
with a set; O(n^3) time (or O(n^2) with incremental set), O(min(n, k)) or
O(alphabet) space.
Variable-size sliding window (used): maintain window [left, right] and a
frequency dict `counts` of characters in the window. Expand `right` each step,
increment `counts[s[right]]`, shrink `left` while `len(counts) > k` (removing
keys whose count hits 0), and update `best = max(best, right - left + 1)`.
Time complexity: O(n) — each index enters and leaves the window at most once.
Space complexity: O(k) — `counts` holds at most k + 1 distinct keys during
shrinking, so at most O(k) (bounded by alphabet size).
Pattern: sliding window (variable size, frequency map).
"""

def longest_substring(s, k):
    left = 0
    best = 0
    counts = {}
    if k <= 0 or not s:
        return 0

    for right in range(len(s)):
        ch = s[right]
        counts[ch] = counts.get(ch, 0) + 1

        while len(counts) > k:
            left_ch = s[left]
            counts[left_ch] -= 1
            if counts[left_ch] == 0:
                del counts[left_ch]
            left += 1

        best = max(best, right - left + 1)
    return best

if __name__ == "__main__":
    assert longest_substring("eceba", 2) == 3
    assert longest_substring("aa", 1) == 2
    assert longest_substring("abc", 0) == 0
    assert longest_substring("", 2) == 0
    assert longest_substring("aabacbebebe", 3) == 7
    print("all tests passed.")