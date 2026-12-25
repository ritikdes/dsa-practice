"""
Container with most water
Given non-negative vertical line heights, find two lines that together with
the x-axis form a container holding the maximum amount of water.

Brute force: test all pairs (i, j) with i < j and compute
min(nums[i], nums[j]) * (j - i), O(n^2) time, O(1) extra space.
Two-pointer greedy approach (used): start at left = 0 and right = len(nums) - 1,
track max area, and move the pointer at the shorter line inward because moving
the taller line cannot increase height above the current shorter wall while width
strictly decreases, O(n) time, O(1) extra space.
Pattern: two pointers (opposite ends, greedy pointer movement).
"""

def container_with_most_water(nums):
    left, right = 0, len(nums) - 1
    best = 0
    while left < right:
        area = min(nums[left], nums[right]) * (right - left)
        best = max(area, best)
        if nums[left] < nums[right]:
            left += 1
        else:
            right -= 1
    return best

if __name__ == "__main__":
    assert container_with_most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert container_with_most_water([1, 1]) == 1
    assert container_with_most_water([]) == 0
    assert container_with_most_water([5]) == 0
    print("all tests passed.")
