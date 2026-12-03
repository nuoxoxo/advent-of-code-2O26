G = open(0).read().splitlines()
R,C = len(G), len(G[0])
p1,p2 = 0,0
for r in range(R):
    for c in range(C):
        if G[r][c] != '#':
            continue
        for rnext in range(r,R):
            for cnext in range(c,C):
                if G[rnext][cnext] != '#':
                    continue
                dr,dc = rnext - r, cnext - c

                rendleft = r + dc
                rendright = rnext + dc

                cendleft = c - dr
                cendright = cnext - dr

                if rendright in range(0,R) \
                and cendright in range(0,C) \
                and G[rendright][cendright] == '#' \
                and rendleft in range(0,R) \
                and cendleft in range(0,C) \
                and G[rendleft][cendleft] == '#':
                    if (r,c) < (rendright,cendright) and (r,c) < (rendleft,cendleft):
                        p2 += 1
                        if dr == 0 or dc == 0:
                            p1 += 1
print(p1)
print(p2)

