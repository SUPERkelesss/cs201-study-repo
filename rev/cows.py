def max_shortest_distance(pos, M):
    diffs = []
    for idx, p in enumerate(pos):
        if idx == 0:
            continue
        else:
            diffs.append(p - pos[idx - 1])
    le = min(diffs) - 1
    ri = pos[-1] + 1
    def remove_rocks(target):
        count = 0
        last = pos[0]
        for i in range(1, len(pos)):
            if pos[i] - last >= target:
                last = pos[i]
            else:
                count += 1
        return count

    while ri > le + 1:
        mid = (le + ri) // 2
        if remove_rocks(mid) <= M:
            le = mid
        else:
            ri = mid
    return le

if __name__ == '__main__':
    L, N, M = map(int, input().split())
    pos = [0]
    for i in range(N):
        pos.append(int(input()))
    pos.append(L)
    print(max_shortest_distance(pos, M))