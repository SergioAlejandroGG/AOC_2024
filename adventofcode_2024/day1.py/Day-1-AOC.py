left = []
right = []

with open("input.txt") as f:
    for line in f:
        a, b = line.split()

        left.append(a)
        right.append(b)

left.sort()
right.sort()

ans = 0
sim = 0
tracker = 0

for i in range(len(left)):
    a = int(left[i])
    b = int(right[i])
    for u in range(len(right)):
        if int(left[i]) == int(right[u]):
            tracker += 1
        
    sim += a * tracker
    dist = abs(a-b)
    tracker = 0
    ans += dist

print(sim)