def minOperations(logs):
    """
    :type logs: List[str]
    :rtype: int
    """
    depth = 0

    for path in logs:
        if path == "../":
            depth -= 1
        elif path == "./":
            pass
        else:
            depth += 1

    return depth if depth > 0 else 0