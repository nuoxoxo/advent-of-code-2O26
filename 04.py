from collections import defaultdict
lines = open(0).read().splitlines()
p1 = 0
for line in lines:
    for window in range(1, len(line)+1):
        found = True
        guess = defaultdict(set)
        for i, c in enumerate(line):
            if c == '?':
                continue
            ofs = i % window
            guess[ofs] |= {c}
            if len(guess[ofs]) > 1:
                found = False
                break
        if found:
            p1 += window
            break
print(p1) # 67813 4035

line = ''
for s in lines: line += s
n = len(line)
p2 = 0
for window in range(1, n+1):
    found = True
    guess = defaultdict(set)
    for i, c in enumerate(line):
        if c == '?':
            continue
        ofs = i % window
        guess[ofs] |= {c}
        if len(guess[ofs]) > 1:
            found = False
            break
    if found:
        p2 += window
        break
print(p2)
