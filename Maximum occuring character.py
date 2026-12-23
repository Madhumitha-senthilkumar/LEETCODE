s = "programming"

freq = {}

for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

max_char = max(freq, key=freq.get)

print(max_char)

s = "banana"

max_char = ""

for ch in s:
    if s.count(ch) > s.count(max_char):
        max_char = ch

print(max_char)
