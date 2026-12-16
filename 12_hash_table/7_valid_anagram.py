def isAnagram(s, t):
    """
    :type s: str
    :type t: str
    :rtype: bool
    """
    if len(s) != len(t):
        return False

    s_dict = {}
    t_dict = {}

    for i in range(len(s)):
        if s[i] not in s_dict:
            s_dict[s[i]] = 0

        if t[i] not in t_dict:
            t_dict[t[i]] = 0

        s_dict[s[i]] += 1
        t_dict[t[i]] += 1

    for char in s_dict:
        if (char in t_dict and t_dict[char] != s_dict[char]) or char not in t_dict:
            return False

    return True

print(isAnagram("anagram", "nagaram"))
print(isAnagram("rat", "car"))


# Given two strings s and t, return true if t is an anagram of s, and false otherwise.
#
# An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.
#
#
#
# Example 1:
#
# Input: s = "anagram", t = "nagaram"
# Output: true
# Example 2:
#
# Input: s = "rat", t = "car"
# Output: false
#
#
# Constraints:
#
# 1 <= s.length, t.length <= 5 * 104
# s and t consist of lowercase English letters.
#
#
# Follow up: What if the inputs contain Unicode characters? How would you adapt your solution to such a case?