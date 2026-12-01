def backspaceCompare(s, t):
    """
    :type s: str
    :type t: str
    :rtype: bool
    """
    def process_backspaces(text):
        typed_chars = []

        for char in text:
            if char == "#":
                if typed_chars:
                    typed_chars.pop()
            else:
                typed_chars.append(char)

        return typed_chars

    return process_backspaces(s) == process_backspaces(t)







# Task examples
print(backspaceCompare("ab#c", "ad#c"))  # Expected: True (both become "ac")
print(backspaceCompare("ab##", "c#d#"))  # Expected: True (both become "")
print(backspaceCompare("a#c", "b"))  # Expected: False ("c" vs "b")

# Additional cases
print(backspaceCompare("abc", "abc"))  # Expected: True
print(backspaceCompare("abc", "abd"))  # Expected: False
print(backspaceCompare("#", "###"))  # Expected: True (both become "")
print(backspaceCompare("###abc", "abc"))  # Expected: True
print(backspaceCompare("a###b", "b"))  # Expected: True
print(backspaceCompare("abc###", "#"))  # Expected: True (both become "")
print(backspaceCompare("abc##d", "ad"))  # Expected: True
print(backspaceCompare("ab#", "ab"))  # Expected: False ("a" vs "ab")
print(backspaceCompare("a#", "a"))  # Expected: False ("" vs "a")
print(backspaceCompare("bxj##tw", "bxo#j##tw"))  # Expected: True (both become "btw")


# Given two strings s and t, return true if they are equal when both are typed into empty text editors. '#' means a backspace character.
#
# Note that after backspacing an empty text, the text will continue empty.
#
#
#
# Example 1:
#
# Input: s = "ab#c", t = "ad#c"
# Output: true
# Explanation: Both s and t become "ac".
# Example 2:
#
# Input: s = "ab##", t = "c#d#"
# Output: true
# Explanation: Both s and t become "".
# Example 3:
#
# Input: s = "a#c", t = "b"
# Output: false
# Explanation: s becomes "c" while t becomes "b".
#
#
# Constraints:
#
# 1 <= s.length, t.length <= 200
# s and t only contain lowercase letters and '#' characters.
#
#
# Follow up: Can you solve it in O(n) time and O(1) space?
