from collections import defaultdict


def can_tour(n,sr,sc):
    visited = [[False] * n for _ in range(n)]
    graph = defaultdict(list)
    for r in range(n):
        for c in range(n):
            avail = [(r-2, c-1), (r-2, c+1), (r-1, c-2), (r+1, c-2), (r-1, c+2), (r+1, c+2), (r+2, c-1), (r+2, c+1)]
            for tar_r, tar_c in avail:
                if 0 <= tar_c < n and 0 <= tar_r < n:
                    graph[(r,c)].append((tar_r, tar_c))

    def get_degree(r, c):
        count = 0
        for nr, nc in graph[(r, c)]:
            if not visited[nr][nc]:
                count += 1
        return count

    def backtrack(r, c, count):
        if count == n**2:
            return True

        visited[r][c] = True
        next_moves = []
        for tar_r, tar_c in graph[(r, c)]:
            if not visited[tar_r][tar_c]:
                degree = get_degree(tar_r, tar_c)
                next_moves.append((degree, tar_r, tar_c))
        next_moves.sort()
        for degree, tar_r, tar_c in next_moves:
            if backtrack(tar_r, tar_c, count + 1):
                return True
        visited[r][c] = False
        return False

    return backtrack(sr, sc, 1)

n = int(input())
sr, sc = map(int, input().split())
if can_tour(n,sr,sc):
    print("success")
else:
    print("fail")