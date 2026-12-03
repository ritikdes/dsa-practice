"""
Valid palindrome
Return True if the string reads the same forwards and backwards, ignoring case and non-alphanumeric characters.

Clean-first approach: filter to lowercase alphanumeric chars and compare with reversed string, O(n) extra space for the cleaned string.
Two-pointer approach: move left and right inward, skipping non-alphanumeric chars and comparing lowercase pairs in place O(n) time, O(1) space.
Less-space: two-pointer approach uses less space because it checks characters in place without allocating a new string
Pattern: two-pointers (opposite ends, skipping invalid characters)
"""

def valid_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left].isalnum():
            if s[right].isalnum():
                if s[left].lower() == s[right].lower():
                    left += 1
                    right -= 1
                else:
                    return False
            else:
                right -= 1
        else:
            left += 1
    return True


if __name__ == "__main__":
    assert valid_palindrome("") is True
    assert valid_palindrome("A man, a plan, a canal: Panama") is True
    assert valid_palindrome("race a car") is False
    assert valid_palindrome(".,") is True
    print("all tests passed.")