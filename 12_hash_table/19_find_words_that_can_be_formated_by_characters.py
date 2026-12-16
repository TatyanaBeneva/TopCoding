from collections import Counter


def countCharacters(words, chars):
    """
    :type words: List[str]
    :type chars: str
    :rtype: int
    """
    chars_index = Counter(chars)
    res = 0

    for word in words:
        chars_count = chars_index.copy()
        is_formed = True
        for char in word:
            if char not in chars_count or chars_count[char] == 0:
                is_formed = False
                break

            chars_count[char] -= 1

        if is_formed:
            res += len(word)

    return res

print(countCharacters(["cat","bt","hat","tree"],"atach"))
print(countCharacters(["hello","world","leetcode"],"welldonehoneyr"))

# You are given an array of strings words and a string chars.
#
# A string is good if it can be formed by characters from chars (each character can only be used once).
#
# Return the sum of lengths of all good strings in words.
#
#
#
# Example 1:
#
# Input: words = ["cat","bt","hat","tree"], chars = "atach"
# Output: 6
# Explanation: The strings that can be formed are "cat" and "hat" so the answer is 3 + 3 = 6.
# Example 2:
#
# Input: words = ["hello","world","leetcode"], chars = "welldonehoneyr"
# Output: 10
# Explanation: The strings that can be formed are "hello" and "world" so the answer is 5 + 5 = 10.
#
#
# Constraints:
#
# 1 <= words.length <= 1000
# 1 <= words[i].length, chars.length <= 100
# words[i] and chars consist of lowercase English letters.