def backspaceCompare(s, t):
    """
    :type s: str
    :type t: str
    :rtype: bool
    """

    def remove_backspaces(text, index, stack):
        if index < len(text):
            if text[index] == "#":
                if len(stack) > 0:
                    stack.pop()
            else:
                stack.append(text[index])

        return stack

    s_stack = []
    t_stack = []

    for i in range(max(len(s), len(t))):
        s_stack = remove_backspaces(s, i, s_stack)
        t_stack = remove_backspaces(t, i, t_stack)

    return s_stack == t_stack

print(backspaceCompare("#", "z#"))
print(backspaceCompare("#", "#"))
# def backspaceCompare(self, s, t):
#         """
#         :type s: str
#         :type t: str
#         :rtype: bool
#         """
#         def remove_backspaces(text, index, stack):
#             if index < len(text):
#                 if text[index] == "#" and len(stack) > 0:
#                     stack.pop()
#                 else:
#                     stack.append(text[index])
#
#             return stack
#
#         s_stack = []
#         t_stack = []
#
#         for i in range(max(len(s), len(t))):
#             s_stack = remove_backspaces(s, i, s_stack)
#             t_stack = remove_backspaces(t, i, t_stack)
#
#         return True if len(s_stack) == 0 and len(t_stack) == 0 else "".join(s_stack) == "".join(t_stack)