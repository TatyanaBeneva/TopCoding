def isIsomorphic(s, t):
    """
    :type s: str
    :type t: str
    :rtype: bool
    """
    iso_dict = {}
    word = ""

    for i in range(len(s)):
        if s[i] not in iso_dict and t[i] not in iso_dict.values():
            iso_dict[s[i]] = t[i]
        elif s[i] not in iso_dict and t[i] in iso_dict.values():
            iso_dict[s[i]] = s[i]

        word += iso_dict[s[i]]

    return t == word

print(isIsomorphic("egg", "add"))
print(isIsomorphic("ab", "aa"))

# Given two strings s and t, determine if they are isomorphic.
#
# Two strings s and t are isomorphic if the characters in s can be replaced to get t.
#
# All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters may map to the same character, but a character may map to itself.
#
#
#
# Example 1:
#
# Input: s = "egg", t = "add"
# Output: true
# Example 2:
#
# Input: s = "foo", t = "bar"
# Output: false
# Example 3:
#
# Input: s = "paper", t = "title"
# Output: true
#
#
# Constraints:
#
# 1 <= s.length <= 5 * 104
# t.length == s.length
# s and t consist of any valid ascii character.