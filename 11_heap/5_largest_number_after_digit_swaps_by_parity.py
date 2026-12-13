def largestInteger(num):
    """
    :type num: int
    :rtype: int
    """
    max_num = num
    num = [int(el) for el in str(num)]
    first = 0
    second = 1

    while first < len(num) and second < len(num):
        if (num[first] % 2 == num[second] % 2 == 0 or (num[first] % 2 != 0 and num[second] % 2 != 0)) and num[first] < \
                num[second]:
            num[first], num[second] = num[second], num[first]

        second += 1

        max_num = max(max_num, int("".join([str(el) for el in num])))

        if first == second:
            second += 1

        if second == len(num):
            first += 1
            second = first + 1

    return int(max_num)

print(largestInteger(2468))

# You are given a positive integer num. You may swap any two digits of num that have the same parity (i.e. both odd digits or both even digits).
#
# Return the largest possible value of num after any number of swaps.
#
#
#
# Example 1:
#
# Input: num = 1234
# Output: 3412
# Explanation: Swap the digit 3 with the digit 1, this results in the number 3214.
# Swap the digit 2 with the digit 4, this results in the number 3412.
# Note that there may be other sequences of swaps but it can be shown that 3412 is the largest possible number.
# Also note that we may not swap the digit 4 with the digit 1 since they are of different parities.
# Example 2:
#
# Input: num = 65875
# Output: 87655
# Explanation: Swap the digit 8 with the digit 6, this results in the number 85675.
# Swap the first digit 5 with the digit 7, this results in the number 87655.
# Note that there may be other sequences of swaps but it can be shown that 87655 is the largest possible number.
#
#
# Constraints:
#
# 1 <= num <= 109