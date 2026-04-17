def longestPalindrome( s: str) -> str:

    t= "#" + "#".join(s) + "#"
    n = len(t)
    p = [0] * n
    center = 0
    right = 0

    for i in range(n):
        mirror = 2 * center - i

        if i < right:
            p[i] = min(right - i, p[mirror])

        while i + p[i] + 1 < n and i - p[i] - 1 >= 0 and t[i + p[i] + 1] == t[i - p[i] - 1]:
            p[i] += 1

        if i + p[i] > right:
            center = i
            right = i + p[i]
    
    max_len = max(p)
    center_index = p.index(max_len)
    string = t[center_index - max_len:center_index + max_len + 1].replace("#", "")
    return string
test = "babad"
print(longestPalindrome(test))