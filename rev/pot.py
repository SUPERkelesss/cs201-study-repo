def pot(a_max, b_max, c):
    maxs = (a_max, b_max)
    def fill(vols, pot):
        if pot == 0:
            return (maxs[0], vols[1])
        else:
            return (vols[0], maxs[1])
    def drop(vols, pot):
        if pot == 0:
            return (0, vols[1])
        else:
            return (vols[0], 0)
    def pour(vols, pot1, pot2):
        stat = list(vols)
        if vols[pot1] > maxs[pot2] - vols[pot2]:
            stat[pot1] = vols[pot1] - maxs[pot2] + vols[pot2]
            stat[pot2] = maxs[pot2]
        else:
            stat[pot2] = vols[pot2] + vols[pot1]
            stat[pot1] = 0
        return tuple(stat)
    visited = {(0,0)}
    sol = []
    def backtrack(stat, oprs):
        if c in stat:
            sol.append(oprs[:])
            return
        for idx, vol in enumerate(stat):
            if vol < maxs[idx]:
                next = fill(stat, idx)
                if next not in visited:
                    oprs.append((0, idx))
                    visited.add(next)
                    backtrack(next, oprs)
                    oprs.pop()
        for idx, vol in enumerate(stat):
            if vol > 0:
                next = drop(stat, idx)
                if next not in visited:
                    oprs.append((1, idx))
                    visited.add(next)
                    backtrack(next, oprs)
                    oprs.pop()
        if stat[0] > 0 and stat[1] < maxs[1]:
            next = pour(stat, 0, 1)
            if next not in visited:
                oprs.append((2, 0, 1))
                visited.add(next)
                backtrack(next, oprs)
                oprs.pop()
        if stat[1] > 0 and stat[0] < maxs[0]:
            next = pour(stat, 1, 0)
            if next not in visited:
                oprs.append((2, 1, 0))
                visited.add(next)
                backtrack(next, oprs)
                oprs.pop()
    backtrack((0,0), [])
    if not sol:
        print("Impossible")
        return
    else:
        min_step = 0x3F3F3F3F
        for oprs in sol:
            if len(oprs) < min_step:
                ans = oprs
                min_step = len(oprs)
        for opr in sol:
            if opr[0] == 0:
                print(f"FILL({opr[1] + 1})")
            if opr[1] == 1:
                print(f"DROP({opr[1] + 1})")
            if opr[1] == 2:
                print(f"POUR({opr[1] + 1, opr[2] + 1})")
        return

if __name__ == '__main__':
    a, b, c = map(int, input().split())
    pot(a, b, c)