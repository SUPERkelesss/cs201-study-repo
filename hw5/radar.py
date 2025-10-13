from math import sqrt

def radar_num():
    n, d = map(int,input().split())
    if (n==0) and (d==0):
        raise EOFError
    island_pos = []
    for _ in range(n):
        x, y = map(int, input().split())
        island_pos.append((x,y))
    #数据读入结束
    radar_pos = []
    for x,y in island_pos:
        if y>d:
            return -1
        else:
            le = x - sqrt(d**2 - y**2)
            ri = x + sqrt(d**2 - y**2)
            radar_pos.append((le,ri))

    radar_pos.sort(key = lambda x: x[1])
    count = 1
    ptr = radar_pos[0][1]
    for le,ri in radar_pos:
        if ptr>= le:
            pass
        else:
            count += 1
            ptr = ri
    
    return count

index = 1
while True:
    try:
        n = radar_num()
        print(f"Case {index}: {n}")
        index += 1
        input()
    except:
        break
