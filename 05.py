from collections import defaultdict
#CMD = open(0).read().strip().split()
#LINE = '[9] [*9] [/2] [1->9] [oct] [bksp]'
LINE = '[*6] [4] [oct] [7] [bksp] [*9] [1->9] [/2] [0->9]'
CMD = LINE.split()
print(CMD)
# every number reachable
Q = [(0,0)]
#p1 = 0
p1 = set()
#"""
while Q:
    press, disp = Q.pop(0)
    #p1 += disp
    p1.add(disp)
    if press < 3:
        for cmd in CMD:
            if '->' in cmd:
                line = cmd[1:-1]
                l,r = line.split('->')
                s = str(disp)
                tmp = ''
                for i,c in enumerate(s):
                    if c == l:
                        tmp += r
                    else:
                        tmp += c
                Q.append((press + 1, int(tmp)))
            elif '*' in cmd:
                if cmd == '[*6]':
                    Q.append( (press + 1, disp * 6) )
                else:
                    Q.append( (press + 1, disp * 9) )
            elif cmd == '[4]':
                Q.append( (press + 1, disp * 10 + 4) )
            elif cmd == '[7]':
                Q.append( (press + 1, disp * 10 + 7) )
            elif cmd == '[oct]':
                Q.append( (press + 1, int(oct(disp)[2:])) )
            elif cmd == '[bksp]':
                Q.append( (press + 1, disp // 10) )
            elif cmd == '[/2]':
                Q.append( (press + 1, disp // 2) )
            else:
                assert False
print(sum(p1))
#"""
Q = [(0,0)]
p2 = set()
while Q:
    press, disp = Q.pop(0)
    if disp not in p2:
        p2.add(disp)
        for cmd in CMD:
            res = None
            if '->' in cmd:
                line = cmd[1:-1]
                l,r = line.split('->')
                s = str(disp)
                tmp = ''
                for i,c in enumerate(s):
                    if c == l:
                        tmp += r
                    else:
                        tmp += c
                res = int(tmp)#Q.append((press + 1, int(tmp)))
            elif '*' in cmd:
                if cmd == '[*6]':
                    res = disp * 6#Q.append( (press + 1, disp * 6) )
                else:
                    res = disp * 9#Q.append( (press + 1, disp * 9) )
            elif cmd == '[4]':
                res = disp * 10 + 4#Q.append( (press + 1, disp * 10 + 4) )
            elif cmd == '[7]':
                res = disp * 10 + 7#Q.append( (press + 1, disp * 10 + 7) )
            elif cmd == '[oct]':
                res = int(oct(disp)[2:])#Q.append( (press + 1, int(oct(disp)[2:])) )
            elif cmd == '[bksp]':
                res = disp//10#Q.append( (press + 1, disp // 10) )
            elif cmd == '[/2]':
                res = disp//2#Q.append( (press + 1, disp // 2) )
            #print(press, disp, cmd)
            assert res is not None
            if res % 10000 == res:
                Q.append((press + 1, res))
print(sum(p2))
