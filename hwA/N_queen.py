class Solution:
    def solveNQueens(self, n: int):
        ans = []
        board = [['.' for _ in range(n)] for _ in range(n)]
        mem_col = [False for _ in range(n)]
        mem_diag1 = [False for _ in range(2 * n - 1)]
        mem_diag2 = [False for _ in range(2 * n - 1)]

        def checking_diag_valid(row, col):
            if mem_col[col] or mem_diag1[col - row + n - 1] or mem_diag2[col + row]:
                return False
            return True

        def backtracking(remain):
            if remain == 0:
                temp = []
                for item in board:
                    temp.append("".join(item))
                ans.append(temp)
            for index in range(n):
                if checking_diag_valid(n - remain, index):
                    mem_col[index] = True
                    mem_diag1[index + remain - 1] = True
                    mem_diag2[index + n - remain] = True
                    board[n - remain][index] = 'Q'
                    backtracking(remain - 1)
                    board[n - remain][index] = '.'
                    mem_col[index] = False
                    mem_diag1[index + remain - 1] = False
                    mem_diag2[index + n - remain] = False

        backtracking(n)
        return ans

print(Solution.solveNQueens(1,9))