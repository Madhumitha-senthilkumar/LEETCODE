# Given an input string (s) and a pattern (p), implement wildcard pattern matching with support for '?' and '*' where:

# '?' Matches any single character.
# '*' Matches any sequence of characters (including the empty sequence).
# The matching should cover the entire input string (not partial).

 

# Example 1:

# Input: s = "aa", p = "a"
# Output: false
# Explanation: "a" does not match the entire string "aa".
# Example 2:

# Input: s = "aa", p = "*"
# Output: true
# Explanation: '*' matches any sequence.
# Example 3:

# Input: s = "cb", p = "?a"
# Output: false
# Explanation: '?' matches 'c', but the second letter is 'a', which does not match 'b'.

s = input("Enter string: ")
p = input("Enter pattern: ")

def match(i, j):
    if j == len(p):
        return i == len(s)

    if p[j] == '*':
        return match(i, j + 1) or (i < len(s) and match(i + 1, j))

    if i < len(s) and (p[j] == '?' or s[i] == p[j]):
        return match(i + 1, j + 1)

    return False

print(match(0, 0))
