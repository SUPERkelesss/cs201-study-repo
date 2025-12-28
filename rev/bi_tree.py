def count_lr(a,b):
    count_l = 0
    count_r = 0
    while a > 1 or b > 1:
        if a > b:
            if b > 1:
                count_l += a // b
                a = a % b
            else:
                count_l += a - 1
                a = 1
        elif b > a:
            if a > 1:
                count_r += b // a
                b = b % a
            else:
                count_r += b - 1
                b = 1
    return count_l, count_r

if __name__ == '__main__':
    n = int(input())
    for i in range(n):
        a, b = map(int, input().split())
        print(f"Scenario #{i+1}:")
        l , r = count_lr(a, b)
        print(f"{l} {r}")
        print()

