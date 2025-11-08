def intDivide(n):
    if n == 0:
        print(0)
        return
    mem = {}
    def child_divide(num, limit):
        if num == 0:
            return 1
        if (num, limit) in mem:
            return mem[(num, limit)]
        total = 0
        for i in range(limit, 0, -1):
            if num-i <= i:
                newLimit = num-i
            else:
                newLimit = i

            total += child_divide(num-i, newLimit)

        mem[(num, limit)] = total

        return total

    ans = child_divide(n, n)
    print(ans)

while True:
    try:
        n = int(input())
        intDivide(n)
    except EOFError:
        break
