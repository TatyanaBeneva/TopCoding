def longestCommonPrefix(strs):
    """
    :type strs: List[str]
    :rtype: str
    """
    prefix = ""
    curr_char = ""

    for i, char in enumerate(strs[0]):
        curr_char += char
        for j in range(1, len(strs)):
            if len(strs[j]) <= i:
                return prefix

            if curr_char != strs[j][:i+1]:
                return prefix

        prefix = curr_char

    return prefix


# print(longestCommonPrefix(["flower","flow","flight"]))
# print(longestCommonPrefix(["dog","racecar","car"]))
print(longestCommonPrefix(["abc", "a"]))

# Write a function to find the longest common prefix string amongst an array of strings.
#
# If there is no common prefix, return an empty string "".
#
#
# ["flower","flow","flight"]
# Example 1:
#
# Input: strs = ["flower","flow","flight"]
# Output: "fl"
# Example 2:
#
# Input: strs = ["dog","racecar","car"]
# Output: ""
# Explanation: There is no common prefix among the input strings.
#
#
# Constraints:
#
# 1 <= strs.length <= 200
# 0 <= strs[i].length <= 200
# strs[i] consists of only lowercase English letters.