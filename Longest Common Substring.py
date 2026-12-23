#Longest Common Substring

def longestCommonSubstring(s1, s2):

    result = ""

    for i in range(len(s1)):
        for j in range(i + 1, len(s1) + 1):

            sub = s1[i:j]

            if sub in s2:
                if len(sub) > len(result):
                    result = sub

    return result


s1 = "abcjklp"
s2 = "acjkp"

print(longestCommonSubstring(s1, s2))
