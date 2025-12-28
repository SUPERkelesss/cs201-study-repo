from collections import deque
class Solution:
    def snakesAndLadders(self, board):
        n = len(board)
        board_linear = [-1 for _ in range(n**2)]
        board.reverse()
        for row_index in range(n):
            row = board[row_index]
            if row_index % 2 != 0:
                row.reverse()
            for col_index in range(n):
                if row[col_index] != -1:
                    board_linear[row_index * n + col_index] = row[col_index] - 1

        def bfs():
            visited = [False for _ in range(n ** 2)]
            visited[0] = True
            queue = deque()
            queue.append(0)
            steps = 0
            while queue:
                level_size = len(queue)
                for _ in range(level_size):
                    cur = queue.popleft()
                    if cur == n**2-1:
                        return steps
                    for dice in range(1,7):
                        next = cur + dice
                        if next >= n**2:
                            continue
                        if board_linear[next] != -1:
                            target = board_linear[next]
                            if not visited[target]:
                                visited[target] = True
                                queue.append(target)
                        else:
                            if not visited[next]:
                                visited[next] = True
                                queue.append(next)
                steps += 1
            return -1

        return bfs()

board = [[-1,1,1,1],[-1,7,1,1],[16,1,1,1],[-1,1,9,1]]
print(Solution.snakesAndLadders(1,board))