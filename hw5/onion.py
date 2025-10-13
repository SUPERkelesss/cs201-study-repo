covers = int(input())
onion = []
for _ in range(covers):
    row = list(map(int, input().split()))
    onion.append(row)

max_sum = 0
for cover in range(covers//2):
    summ = 0
    summ += sum([onion[cover][x] for x in range(cover, covers-cover-1)])
    summ += sum([onion[covers - cover -1][x] for x in range(covers-cover-1, cover, -1)])
    summ += sum([onion[x][covers - cover -1] for x in range(cover, covers-cover-1)])
    summ += sum([onion[x][cover] for x in range(covers-cover-1, cover, -1)])
    if summ > max_sum:
        max_sum = summ
    print(summ)

if (covers%2 == 1) and (onion[covers//2][covers//2] > max_sum):
    max_sum = onion[covers//2][covers//2]
    print(onion[covers//2][covers//2])

print(max_sum)