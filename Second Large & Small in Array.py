#Second Largest  & Smallest element in an Array

arr = list(map(int, input().split()))
unique = list(set(arr))
unique.sort()

if len(unique) < 2:
  print("Second Largest and Second Smallest Not found")
else:
  print("Second Largest : ", unique[-2])
  print("Second Smallest: ", unique[1])
