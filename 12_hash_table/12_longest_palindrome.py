def longestPalindrome(s):
    """
    :type s: str
    :rtype: int
    """
    char_dict = {}

    for char in s:
        if char not in char_dict:
            char_dict[char] = 0

        char_dict[char] += 1

    palindrome = ""
    is_first = True

    for key, value in char_dict.items():
        if value % 2 == 0:
            palindrome += value * key
        elif value > 1:
            palindrome += key * (value - 1)

            if is_first:
                palindrome += key
                is_first = False
        elif is_first:
            palindrome += key
            is_first = False

    return len(palindrome)

print(longestPalindrome("aaabbbcccdddeee"))

# Given a string s which consists of lowercase or uppercase letters, return the length of the longest palindrome that can be built with those letters.
#
# Letters are case sensitive, for example, "Aa" is not considered a palindrome.
#
#
#
# Example 1:
#
# Input: s = "abccccdd"
# Output: 7
# Explanation: One longest palindrome that can be built is "dccaccd", whose length is 7.
# Example 2:
#
# Input: s = "a"
# Output: 1
# Explanation: The longest palindrome that can be built is "a", whose length is 1.
#
#
# Constraints:
#
# 1 <= s.length <= 2000
# s consists of lowercase and/or uppercase English letters only.