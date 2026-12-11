def firstUniqChar(s):
    """
    :type s: str
    :rtype: int
    """
    if len(s) == 1:
        return 0

    curr_index = 0

    while curr_index < len(s):
        char = s[curr_index]

        for i in range(len(s)):
            if i != curr_index and char == s[i]:
                break

            if len(s) - 1 == i:
                return curr_index

        curr_index += 1

    return -1

print(firstUniqChar("zza"))

# Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.
#
#
#
# Example 1:
#
# Input: s = "leetcode"
# Output: 0
# Example 2:
#
# Input: s = "loveleetcode"
# Output: 2
# Example 3:
#
# Input: s = "aabb"
# Output: -1
#
#
# Constraints:
#
# 1 <= s.length <= 105
# s consists of only lowercase English letters.