data = []
core = []
data_rows, data_cols, core_rows, core_cols = map(int,input().split())
for _ in range(data_rows):
    data_row = list(map(int,input().split()))
    data.append(data_row)
for _ in range(core_rows):
    core_row = list(map(int,input().split()))
    core.append(core_row)
result_cols = data_cols - core_cols + 1
result_rows = data_rows - core_rows + 1
result = [[0] * result_cols for _ in range(result_rows)]
for i in range(result_rows):
    for j in range(result_cols):
        convol = 0
        for k in range(core_rows):
            for l in range(core_cols):
                convol += core[k][l] * data[i+k][j+l]
        result[i][j] = convol
for row in result:
    print(' '.join(map(str,row)))