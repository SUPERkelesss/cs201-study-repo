def storge_saving_multiply():
    n, m1, m2 = map(int, input().split())
    mat1 = [[] for _ in range(n)]
    mat2 = [dict() for _ in range(n)]
    for _ in range(m1):
        row, col, val = map(int, input().split())
        mat1[row].append((col, val))
    for _ in range(m2):
        row, col, val = map(int, input().split())
        mat2[col][row] = val
    res_mat = [[] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            total = 0
            for k, val_1 in mat1[i]:
                if k in mat2[j]:
                    total += val_1 * mat2[j][k]
            if total != 0:
                res_mat[i].append((j, total))
    for res_row in range(n):
        if res_mat[res_row]:
            for res_col, val in res_mat[res_row]:
                print(res_row, res_col, val)

storge_saving_multiply()