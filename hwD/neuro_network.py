from collections import defaultdict, deque


def if_ring(n, neuro, incomes, outcomes):
    indegree = [len(income) for income in incomes]
    queue = deque()
    count = 0
    for i in range(n):
        if indegree[i] == 0:
            queue.append(i)

    while queue:
        cur = queue.popleft()
        count += 1
        for outcome in outcomes[cur].keys():
            indegree[outcome] -= 1
            if indegree[outcome] == 0:
                queue.append(outcome)

    return count != n

def topo_sorting(n, neuro, incomes, outcomes):
    stat = []
    for i in range(n):
        if incomes[i]:
            stat.append(-neuro[i][1])
        else:
            stat.append(neuro[i][0])

    ends = []
    for i in range(n):
        if not outcomes[i]:
            ends.append(i)

    starts = []
    for i in range(n):
        if not incomes[i]:
            starts.append(i)

    queue = deque(starts)
    indegree = [len(income) for income in incomes]
    while queue:
        item = queue.popleft()
        if stat[item] > 0:
            for outcome, W in outcomes[item].items():
                stat[outcome] += W * stat[item]
        for outcome, W in outcomes[item].items():
            indegree[outcome] -= 1
            if indegree[outcome] == 0:
                queue.append(outcome)

    ans = []
    for end in ends:
        if stat[end] > 0:
            ans.append((end, stat[end]))
    if ans:
        for end, stat_end in ans:
            print(f"{end + 1} {stat_end}")
    else:
        print("NULL")
    return

if __name__ == '__main__':
    n, p = map(int, input().split())
    neuro = []
    for _ in range(n):
        start, U = map(int, input().split())
        neuro.append((start, U))
    incomes = [{} for _ in range(n)]
    outcomes = [{} for _ in range(n)]
    for _ in range(p):
        i, j, W = map(int, input().split())
        i -= 1
        j -= 1
        if j in outcomes[i]:
            incomes[j][i] += W
            outcomes[i][j] += W
        else:
            incomes[j][i] = W
            outcomes[i][j] = W
    if if_ring(n, neuro, incomes, outcomes):
        print("NULL")
    else:
        topo_sorting(n, neuro, incomes, outcomes)