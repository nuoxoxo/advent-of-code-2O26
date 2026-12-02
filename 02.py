L = open(0).read().strip()
wp = 'roygbv'
p1 = 0
for i,c in enumerate(L):
    if i != 0:
        p1 += 1
    while c != wp[p1 % len(wp)]:
        p1 += 1
print(p1)

from collections import Counter

counter = Counter(L)
p2 = 0
while any( counter.values() ):
    furthest = None
    best = -1
    for c, dist in counter.items():
        if dist != 0:
            step = 1
            while c != wp[(p2 + step) % len(wp)]:
                step += 1
            if best < step:
                best = step
                furthest = c
    p2 += best
    counter[furthest] -= 1
print(p2)
