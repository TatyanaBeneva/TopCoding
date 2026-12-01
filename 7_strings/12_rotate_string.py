def rotateString(s, goal):
    """
    :type s: str
    :type goal: str
    :rtype: bool
    """
    if len(s) != len(goal):
        return False

    rotated_string = s

    for shift in range(len(s)):
        if rotated_string == goal:
            return True

        first_char = rotated_string[0]
        remaining_chars = rotated_string[1:]
        rotated_string = remaining_chars + first_char

    return False



print(rotateString("abcde", "cdeab"))  # Expected: True
print(rotateString("abcde", "abced"))  # Expected: False
print(rotateString("abcdef", "abcdef"))  # Expected: True
print(rotateString("abcdefgh", "fghabcde"))  # Expected: True
print(rotateString("abcdef", "fedcba"))  # Expected: False
print(rotateString("ababab", "bababa"))  # Expected: True
print(rotateString("abcdef", "abc"))  # Expected: False
print(rotateString("a", "a"))  # Expected: True
print(rotateString("a", "b"))  # Expected: False


# Given two strings s and goal, return true if and only if s can become goal after some number of shifts on s.
#
# A shift on s consists of moving the leftmost character of s to the rightmost position.
#
# For example, if s = "abcde", then it will be "bcdea" after one shift.
#
#
# Example 1:
#
# Input: s = "abcde", goal = "cdeab"
# Output: true
# Example 2:
#
# Input: s = "abcde", goal = "abced"
# Output: false
#
#
# Constraints:
#
# 1 <= s.length, goal.length <= 100
# s and goal consist of lowercase English letters.
