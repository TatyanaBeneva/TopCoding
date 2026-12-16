def canConstruct(ransomNote, magazine):
    """
    :type ransomNote: str
    :type magazine: str
    :rtype: bool
    """
    note_dict = {}
    magazine_dict = {}

    for i in range(max(len(ransomNote), len(magazine))):
        if len(ransomNote) > i:
            if ransomNote[i] not in note_dict:
                note_dict[ransomNote[i]] = 0

            note_dict[ransomNote[i]] += 1

        if len(magazine) > i:
            if magazine[i] not in magazine_dict:
                magazine_dict[magazine[i]] = 0

            magazine_dict[magazine[i]] += 1

    for char in note_dict:
        if char not in magazine_dict or note_dict[char] > magazine_dict[char]:
            return False

    return True

print(canConstruct("a", "b"))
print(canConstruct("aa", "aab"))

# Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.
#
# Each letter in magazine can only be used once in ransomNote.
#
#
#
# Example 1:
#
# Input: ransomNote = "a", magazine = "b"
# Output: false
# Example 2:
#
# Input: ransomNote = "aa", magazine = "ab"
# Output: false
# Example 3:
#
# Input: ransomNote = "aa", magazine = "aab"
# Output: true
#
#
# Constraints:
#
# 1 <= ransomNote.length, magazine.length <= 105
# ransomNote and magazine consist of lowercase English letters.