def largeGroupPositions(s):
    """
    :type s: str
    :rtype: List[List[int]]
    """
    larger_groups = []
    start_index = 0
    end_index = 0

    for i in range(1, len(s)):
        if s[i - 1] != s[i]:
            end_index = i - 1

            if end_index - start_index >= 2:
                larger_groups.append([start_index, end_index])

            start_index = i
        else:
            end_index = i

    if end_index - start_index >= 2:
        larger_groups.append([start_index, end_index])

    return larger_groups








print(largeGroupPositions("abbxxxxzzy"))  # Expected: [[3, 6]]
print(largeGroupPositions("abc"))  # Expected: []
print(largeGroupPositions("abcdddeeeeaabbbcd"))  # Expected: [[3, 5], [6, 9], [12, 14]]

# Boundary cases and additional examples
print(largeGroupPositions("a"))  # Expected: []
print(largeGroupPositions("aa"))  # Expected: []
print(largeGroupPositions("aaa"))  # Expected: [[0, 2]]
print(largeGroupPositions("aaaaaa"))  # Expected: [[0, 5]]
print(largeGroupPositions("aaabcd"))  # Expected: [[0, 2]]
print(largeGroupPositions("abcddd"))  # Expected: [[3, 5]]
print(largeGroupPositions("aaabbbccc"))  # Expected: [[0, 2], [3, 5], [6, 8]]
print(largeGroupPositions("aabbccdd"))  # Expected: []
print(largeGroupPositions("aaabaaa"))  # Expected: [[0, 2], [4, 6]]


# In a string s of lowercase letters, these letters form consecutive groups of the same character.
#
# For example, a string like s = "abbxxxxzyy" has the groups "a", "bb", "xxxx", "z", and "yy".
#
# A group is identified by an interval [start, end], where start and end denote the start and end indices (inclusive) of the group. In the above example, "xxxx" has the interval [3,6].
#
# A group is considered large if it has 3 or more characters.
#
# Return the intervals of every large group sorted in increasing order by start index.
#
#
#
# Example 1:
#
# Input: s = "abbxxxxzzy"
# Output: [[3,6]]
# Explanation: "xxxx" is the only large group with start index 3 and end index 6.
# Example 2:
#
# Input: s = "abc"
# Output: []
# Explanation: We have groups "a", "b", and "c", none of which are large groups.
# Example 3:
#
# Input: s = "abcdddeeeeaabbbcd"
# Output: [[3,5],[6,9],[12,14]]
# Explanation: The large groups are "ddd", "eeee", and "bbb".
#
#
# Constraints:
#
# 1 <= s.length <= 1000
# s contains lowercase English letters only.
