def wordPattern(pattern, s):
    """
    :type pattern: str
    :type s: str
    :rtype: bool
    """
    s = s.split()

    if len(pattern) != len(s):
        return False

    pattern_dict = {}

    for i in range(len(s)):
        if pattern[i] not in pattern_dict and s[i] not in pattern_dict.values():
            pattern_dict[pattern[i]] = s[i]
        elif pattern[i] not in pattern_dict and s[i] in pattern_dict.values():
            return False
        else:
            if s[i] != pattern_dict[pattern[i]]:
                return False

    return True

# Given a pattern and a string s, find if s follows the same pattern.
#
# Here follow means a full match, such that there is a bijection between a letter in pattern and a non-empty word in s.
#
#
#
# Example 1:
#
# Input: pattern = "abba", s = "dog cat cat dog"
# Output: true
# Example 2:
#
# Input: pattern = "abba", s = "dog cat cat fish"
# Output: false
# Example 3:
#
# Input: pattern = "aaaa", s = "dog cat cat dog"
# Output: false
#
#
# Constraints:
#
# 1 <= pattern.length <= 300
# pattern contains only lower-case English letters.
# 1 <= s.length <= 3000
# s contains only lowercase English letters and spaces ' '.
# s does not contain any leading or trailing spaces.
# All the words in s are separated by a single space.