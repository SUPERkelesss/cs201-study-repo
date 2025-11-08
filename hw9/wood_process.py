def max_length(woods, target):
    if sum(woods) < target:
        return 0
    ri = max(woods)
    le = 1
    def cutting_nums(length):
        count = 0
        for wood in woods:
            count += wood//length
        return count

    while ri - le > 1:
        mid = (ri + le) // 2
        nums = cutting_nums(mid)
        if nums >= target:
            le = mid
        if nums < target:
            ri = mid
    return le

N, K  = map(int, input().split())
woods = []
for _ in range(N):
    woods.append(int(input()))
print(max_length(woods, K))