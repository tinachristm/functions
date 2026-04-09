a = []
for i in range(26):
   a.append(chr(ord('A') + i))
print(a)

b = int(input())
print(a[:b])
