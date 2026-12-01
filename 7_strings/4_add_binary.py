def addBinary(a, b):
    """
    :type a: str
    :type b: str
    :rtype: str
    """
    first_index = len(a) - 1
    second_index = len(b) - 1
    carry = 0
    result = []

    while first_index >= 0 or second_index >= 0 or carry:
        total = carry

        if first_index >= 0:
            total += int(a[first_index])
            first_index -= 1

        if second_index >= 0:
            total += int(b[second_index])
            second_index -= 1

        result.append(str(total % 2))
        carry = total // 2

    return "".join(reversed(result))


print(addBinary("11", "1"))
print(addBinary("1010", "1011"))

# Given two binary strings a and b, return their sum as a binary string.
#
#
#
# Example 1:
#
# Input: a = "11", b = "1"
# Output: "100"
# Example 2:
#
# Input: a = "1010", b = "1011"
# Output: "10101"
#
#
# Constraints:
#
# 1 <= a.length, b.length <= 104
# a and b consist only of '0' or '1' characters.
# Each string does not contain leading zeros except for the zero itself.
