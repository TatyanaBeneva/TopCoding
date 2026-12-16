def commonChars(words):
    """
    :type words: List[str]
    :rtype: List[str]
    """
    res = []
    counter_word = []

    for i in range(len(words)):
        char_count = {}

        for char in words[i]:
            if char not in char_count:
                char_count[char] = 0

            char_count[char] += 1

        counter_word.append(char_count)

    for char, value in counter_word[0].items():
        is_in_common = True
        common_value = value
        for word in range(1, len(counter_word)):
            if char not in counter_word[word]:
                is_in_common = False
                break

            if value > counter_word[word][char]:
                common_value = counter_word[word][char]

        if is_in_common:
            for i in range(common_value):
                res.append(char)


    return res

print(commonChars(["bella","label","roller"]))
print(commonChars(["cool","lock","cook"]))

# Given a string array words, return an array of all characters that show up in all strings within the words (including duplicates). You may return the answer in any order.
#
#
#
# Example 1:
#
# Input: words = ["bella","label","roller"]
# Output: ["e","l","l"]
# Example 2:
#
# Input: words = ["cool","lock","cook"]
# Output: ["c","o"]
#
#
# Constraints:
#
# 1 <= words.length <= 100
# 1 <= words[i].length <= 100
# words[i] consists of lowercase English letters.
