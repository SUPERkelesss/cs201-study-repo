def algino(rows:int, cols:int, mapping:list):
    table = [[0 for _ in range(cols)] for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            if mapping[row][col] == '#':
                table[row][col] = -1
            elif mapping[row][col] == 'S':
                starting = (row, col)
            elif mapping[row][col] == 'E':
                ending = (row, col)
    def if_valid(row:int, col:int):
        if row < 0 or col < 0 or row >= rows or col >= cols:
            return False
        if table[row][col] == 0 :
            return True
        return False
    def bfs(row:int, col:int):
        valid_queue = [(row, col, 1)]
        while valid_queue:
            row, col, parent_val = valid_queue.pop(0)
            if if_valid(row, col):
                valid_queue.append((row+1, col, parent_val+1))
                valid_queue.append((row-1, col, parent_val+1))
                valid_queue.append((row, col+1, parent_val+1))
                valid_queue.append((row, col-1, parent_val+1))
                table[row][col] = parent_val
                if row == ending[0] and col == ending[1]:
                    break

    bfs(starting[0], starting[1])
    if table[ending[0]][ending[1]] == 0:
        return "oop!"
    else:
        return table[ending[0]][ending[1]] - 1

n = int(input())
for _ in range(n):
    R, C = map(int, input().split())
    mapping = []
    for i in range(R):
        mapping.append(list(input()))
    print(algino(R, C, mapping))
