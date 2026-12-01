from collections import Counter
import math

A = [ int(_) for _ in open(0).read().splitlines() ]
C = Counter(A)
t3 = dict(C.most_common(3)).keys()
p1 = math.prod(t3)
print(p1)
s3 = dict(C.most_common()[::-1][:3]).keys()
p2 = math.prod(s3)
print(p2)
