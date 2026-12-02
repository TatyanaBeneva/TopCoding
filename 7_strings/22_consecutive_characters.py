def maxPower(s):
    """
    :type s: str
    :rtype: int
    """
    if s == "":
        return 0

    max_power = 1
    curr_power = 1

    for i in range(1, len(s)):
        if s[i-1] == s[i]:
            curr_power += 1
            max_power = max(max_power, curr_power)
        else:
            curr_power = 1
    return max_power


print(maxPower("leetcode"))
print(maxPower("abbcccddddeeeeedcba"))

# The power of the string is the maximum length of a non-empty substring that contains only one unique character.
#
# Given a string s, return the power of s.
#
#
#
# Example 1:
#
# Input: s = "leetcode"
# Output: 2
# Explanation: The substring "ee" is of length 2 with the character 'e' only.
# Example 2:
#
# Input: s = "abbcccddddeeeeedcba"
# Output: 5
# Explanation: The substring "eeeee" is of length 5 with the character 'e' only.
#
#
# Constraints:
#
# 0 <= s.length <= 500
# s consists of only lowercase English letters.