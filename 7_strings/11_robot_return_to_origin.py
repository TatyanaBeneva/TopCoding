def judgeCircle(moves):
    """
    :type moves: str
    :rtype: bool
    """
    valid_moves = {"U": [-1,0], "D": [1,0], "R": [0,1], "L": [0,-1]}
    position = [0,0]

    for move in moves:
        position[0] += valid_moves[move][0]
        position[1] += valid_moves[move][1]


    return position == [0, 0]


print(judgeCircle("UD"))  # Expected: True
print(judgeCircle("LL"))  # Expected: False
print(judgeCircle("U"))  # Expected: False
print(judgeCircle("UUDDLR"))  # Expected: True
print(judgeCircle("UURRDDLL"))  # Expected: True
print(judgeCircle("UUDDLRR"))  # Expected: False
print(judgeCircle("UUUDDLRR"))  # Expected: False


# There is a robot starting at the position (0, 0), the origin, on a 2D plane. Given a sequence of its moves, judge if this robot ends up at (0, 0) after it completes its moves.
#
# You are given a string moves that represents the move sequence of the robot where moves[i] represents its ith move. Valid moves are 'R' (right), 'L' (left), 'U' (up), and 'D' (down).
#
# Return true if the robot returns to the origin after it finishes all of its moves, or false otherwise.
#
# Note: The way that the robot is "facing" is irrelevant. 'R' will always make the robot move to the right once, 'L' will always make it move left, etc. Also, assume that the magnitude of the robot's movement is the same for each move.
#
#
#
# Example 1:
#
# Input: moves = "UD"
# Output: true
# Explanation: The robot moves up once, and then down once. All moves have the same magnitude, so it ended up at the origin where it started. Therefore, we return true.
# Example 2:
#
# Input: moves = "LL"
# Output: false
# Explanation: The robot moves left twice. It ends up two "moves" to the left of the origin. We return false because it is not at the origin at the end of its moves.
#
#
# Constraints:
#
# 1 <= moves.length <= 2 * 104
# moves only contains the characters 'U', 'D', 'L' and 'R'.
