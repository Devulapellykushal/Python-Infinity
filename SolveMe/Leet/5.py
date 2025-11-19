# 5. Longest Palindromic Substring
# Medium
# Topics
# premium lock icon
# Companies
# Hint
# Given a string s, return the longest palindromic substring in s.

 

# Example 1:

# Input: s = "babad"
# Output: "bab"
# Explanation: "aba" is also a valid answer.
# Example 2:

# Input: s = "cbbd"
# Output: "bb"
 

# Constraints:

# 1 <= s.length <= 1000
# s consist of only digits and English letters.


def longest_palindrome(s: str) -> str:
    """Return the longest palindromic substring."""
    if not s:
        return ""
    for size in range(len(s), 0, -1):
        for start in range(0, len(s) - size + 1):
            substr = s[start : start + size]
            if substr == substr[::-1]:
                return substr
    return ""


if __name__ == "__main__":
    s = input("Enter the string: ")
    print("Longest palindromic substring is:", longest_palindrome(s))
