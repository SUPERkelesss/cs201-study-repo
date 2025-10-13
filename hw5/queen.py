def solution():
    solutions = []
    board = [-1]*8

    def check(row, col):
        for prev_row in range(row):
            prev_col = board[prev_row]
            if prev_col == col:
                return False
            if prev_row - prev_col == row - col:
                return False
            if prev_row + prev_col == row + col:
                return False
        return True

    def queen(num):
        if num == 8:
            r_board = [x+1 for x in board]
            solutions.append(''.join(map(str,r_board)))
            return
        for col in range(8):
            if check(num, col):
                board[num] = col
                queen(num+1)
                board[num] = -1
        
    queen(0)
    return solutions

serie = solution()
query_total = int(input())
for _ in range(query_total):
    print(serie[int(input())-1])

