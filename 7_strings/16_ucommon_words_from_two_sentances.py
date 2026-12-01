def uncommonFromSentences(s1, s2):
    """
    :type s1: str
    :type s2: str
    :rtype: List[str]
    """

    uncommon_words = []
    s1_words = s1.split()
    s2_words = s2.split()

    for i in range(max(len(s1_words), len(s2_words))):
        if len(s1_words) > i and s1_words.count(s1_words[i]) == 1 and s1_words[i] not in s2_words:
            uncommon_words.append(s1_words[i])

        if len(s2_words) > i and s2_words.count(s2_words[i]) == 1 and s2_words[i] not in s1_words:
            uncommon_words.append(s2_words[i])

    return uncommon_words

print(uncommonFromSentences("this apple is sweet", "this apple is sour"))
print(uncommonFromSentences("apple apple","banana"))

# A sentence is a string of single-space separated words where each word consists only of lowercase letters.
#
# A word is uncommon if it appears exactly once in one of the sentences, and does not appear in the other sentence.
#
# Given two sentences s1 and s2, return a list of all the uncommon words. You may return the answer in any order.
#
#
#
# Example 1:
#
# Input: s1 = "this apple is sweet", s2 = "this apple is sour"
# Output: ["sweet","sour"]
# Example 2:
#
# Input: s1 = "apple apple", s2 = "banana"
# Output: ["banana"]
#
#
# Constraints:
#
# 1 <= s1.length, s2.length <= 200
# s1 and s2 consist of lowercase English letters and spaces.
# s1 and s2 do not have leading or trailing spaces.
# All the words in s1 and s2 are separated by a single space.