def mostCommonWord(paragraph, banned):
    """
    :type paragraph: str
    :type banned: List[str]
    :rtype: str
    """
    import re

    paragraph = re.sub(r'[^\w\s]', ' ', paragraph)
    words = paragraph.split()
    banned = set(banned)
    words_count = {}
    max_count = 0
    word = ""

    for word in words:
        word = word.lower()

        if word not in banned:
            if word not in words_count:
                words_count[word] = 0

            words_count[word] += 1

    for k, v in words_count.items():
        if v > max_count:
            max_count = v
            word = k

    return word

print(mostCommonWord("Bob hit a ball, the hit BALL flew far after it was hit.",["hit"]))

# Given a string paragraph and a string array of the banned words banned, return the most frequent word that is not banned. It is guaranteed there is at least one word that is not banned, and that the answer is unique.
#
# The words in paragraph are case-insensitive and the answer should be returned in lowercase.
#
#
#
# Example 1:
#
# Input: paragraph = "Bob hit a ball, the hit BALL flew far after it was hit.", banned =["hit"] ["hit"]
# Output: "ball"
# Explanation:
# "hit" occurs 3 times, but it is a banned word.
# "ball" occurs twice (and no other word does), so it is the most frequent non-banned word in the paragraph.
# Note that words in the paragraph are not case sensitive,
# that punctuation is ignored (even if adjacent to words, such as "ball,"),
# and that "hit" isn't the answer even though it occurs more because it is banned.
# Example 2:
#
# Input: paragraph = "a.", banned = []
# Output: "a"
#
#
# Constraints:
#
# 1 <= paragraph.length <= 1000
# paragraph consists of English letters, space ' ', or one of the symbols: "!?',;.".
# 0 <= banned.length <= 100
# 1 <= banned[i].length <= 10
# banned[i] consists of only lowercase English letters.