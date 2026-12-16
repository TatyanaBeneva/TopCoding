def isPathCrossing(path):
    """
    :type path: str
    :rtype: bool
    """
    directions = {
        "N": (-1, 0),
        "S": (1, 0),
        "E": (0, 1),
        "W": (0, -1)
    }
    last_path = [0, 0]
    positions = {(0, 0)}

    for p in path:
        last_path[0] += directions[p][0]
        last_path[1] += directions[p][1]
        new_path = (last_path[0], last_path[1])

        if new_path in positions:
            return True

        positions.add(new_path)

    return False

print(isPathCrossing("NESWW"))


# Given a string path, where path[i] = 'N', 'S', 'E' or 'W', each representing moving one unit north, south, east, or west, respectively. You start at the origin (0, 0) on a 2D plane and walk on the path specified by path.
#
# Return true if the path crosses itself at any point, that is, if at any time you are on a location you have previously visited. Return false otherwise.
#
#
#
# Example 1:
#
#
# Input: path = "NES"
# Output: false
# Explanation: Notice that the path doesn't cross any point more than once.
# Example 2:
#
#
# Input: path = "NESWW"
# Output: true
# Explanation: Notice that the path visits the origin twice.
#
#
# Constraints:
#
# 1 <= path.length <= 104
# path[i] is either 'N', 'S', 'E', or 'W'.