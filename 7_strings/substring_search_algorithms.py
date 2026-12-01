"""Substring searching: return the first match index, or -1.
Empty patterns return 0, matching str.find().
"""


def naive_search(text: str, pattern: str) -> int:
    """Worst time O(n*m), auxiliary space O(1)."""
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1
        if j == m:
            return i
    return -1


def build_lps(pattern: str) -> list[int]:
    """Build longest proper prefix/suffix lengths. Time and space O(m)."""
    lps = [0] * len(pattern)
    length, i = 0, 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            i += 1
    return lps


def kmp_search(text: str, pattern: str) -> int:
    """Worst time O(n+m), auxiliary space O(m)."""
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    lps = build_lps(pattern)
    i = j = 0
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == m:
                return i - j
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1
    return -1


def rabin_karp_search(text: str, pattern: str) -> int:
    """Expected time O(n+m), worst O(n*m), auxiliary space O(1)."""
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    if m > n:
        return -1
    base, modulus = 257, 1_000_000_007
    pattern_hash = window_hash = 0
    highest_power = pow(base, m - 1, modulus)
    for i in range(m):
        pattern_hash = (pattern_hash * base + ord(pattern[i])) % modulus
        window_hash = (window_hash * base + ord(text[i])) % modulus
    for i in range(n - m + 1):
        # Verify equal hashes to rule out collisions without slicing.
        if pattern_hash == window_hash:
            j = 0
            while j < m and text[i + j] == pattern[j]:
                j += 1
            if j == m:
                return i
        if i < n - m:
            window_hash = (
                (window_hash - ord(text[i]) * highest_power) * base
                + ord(text[i + m])
            ) % modulus
    return -1


if __name__ == '__main__':
    from itertools import product

    algorithms = (naive_search, kmp_search, rabin_karp_search)
    cases = [('ABABCABC', 'ABC'), ('', ''), ('', 'a'), ('abc', ''),
             ('abc', 'abcd'), ('aaaaaa', 'aaab'), ('aaaaaa', 'aaa'),
             ('hello', 'lo'), ('hello', 'hello'), ('a😀б', '😀б')]
    # Exhaustive short binary strings, compared with Python's str.find.
    strings = [''.join(p) for size in range(7) for p in product('ab', repeat=size)]
    cases.extend((text, pattern) for text in strings for pattern in strings if len(pattern) <= 4)
    for algorithm in algorithms:
        for text, pattern in cases:
            assert algorithm(text, pattern) == text.find(pattern), (algorithm.__name__, text, pattern)
        print(f'{algorithm.__name__}: {algorithm("ABABCABC", "ABC")} ({len(cases)} tests passed)')
    assert build_lps('ABABCABAB') == [0, 0, 1, 2, 0, 1, 2, 3, 4]
