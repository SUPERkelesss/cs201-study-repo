def if_valid(n, req):
    fa = [i for i in range(2 * n)]
    def find(i):
        if fa[i] == i:
            return i
        else:
            fa[i] = find(fa[i])
            return fa[i]
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            fa[ra] = rb
    for pl1, pl2, flag in req:
        if flag == 0:
            union(pl1, pl2)
            union(pl1 + n, pl2 + n)
        elif flag == 1:
            union(pl1, pl2 + n)
            union(pl1 + n, pl2)
        if find(pl1) == find(pl1 + n) or find(pl2) == find(pl2 + n):
            return "NO"
    return "YES"

if __name__ == '__main__':
    n, m = map(int, input().split())
    req = []
    for i in range(m):
        in1, in2, flag = map(int, input().split())
        req.append((in1, in2, flag))
    print(if_valid(n, req))