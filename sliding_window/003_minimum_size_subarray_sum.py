"""
Minimum size subarray sum
Given a list of positive integers and a target, return the smallest length of a contiguous subarray whose sum is at least target, or 0 if none exists.

Brute force: check all subarrays (i, j) and sum them; O(n^2) or O(n^3) time,
O(1) extra space.
Variable-size sliding window (used): expand `right`, add `nums[right]` to
`window_sum`, and while `window_sum >= target`, record `right - left + 1`,
subtract `nums[left]`, and advance `left`.
Time complexity: O(n) — each element is added and removed at most once.
Space complexity: O(1) — only pointers, running sum, and best length.
Pattern: sliding window (variable size, monotonic sum on positive numbers).
"""

def minimum_size_subarray_sum(nums, target):
    if not nums or target <= 0:
        return 0

    left = 0
    window_sum = 0
    best = len(nums) + 1

    for right in range(len(nums)):
        window_sum += nums[right]

        while window_sum >= target:
            best = min(best, right - left + 1)
            window_sum -= nums[left]
            left += 1
            
    if best != len(nums) + 1:
        return best
    else:
        return 0

if __name__ == "__main__":
    assert minimum_size_subarray_sum([], 4) == 0
    assert minimum_size_subarray_sum([2, 3, 1, 2, 4, 3], 7) == 2
    assert minimum_size_subarray_sum([1, 4, 4], 4) == 1
    assert minimum_size_subarray_sum([1, 1, 1, 1], 11) == 0
    print("all tests passed.")