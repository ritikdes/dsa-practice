"""
Maximum average subarray
Given a list and an integer k, return the maximum average of any contiguous subarray of length k.

Brute force: compute the sum of every contiguous slice of length k from scratch and divide by k, taking the maximum; O(n * k) time, O(1) extra space.
Fixed-size sliding window(used): compute the initial window sum of the first k elements, then slide right from k to len(nums) - 1 by adding numns[right] and subtracting nums[right - k], tracking max window sum and returning best / k; O(n) time, O(1) extra space.
Invalid-edge inputs: if nums is empty, k <= 0 or k > len(nums), no full subarray of length k exists so return 0
Pattern: sliding window (fixed sized k)
"""

def maximum_average_subarray(nums, k):
    if not nums or k <= 0 or k > len(nums):
        return 0

    window = sum(nums[:k])
    best = window
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]
        best = max(best, window)
    return best / k

if __name__ == "__main__":
    assert(maximum_average_subarray([1, 12, -5, -6, 50, 3], 4)) == 12.75
    assert(maximum_average_subarray([5], 1)) == 5.0
    assert(maximum_average_subarray([-1, -2, -3, -4], 2)) == -1.5
    assert(maximum_average_subarray([1, 7, 3],  -2)) == 0
    assert(maximum_average_subarray([1, 7, 3],  4)) == 0
    print("all tests passed.")