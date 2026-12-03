"""
Container with most water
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
