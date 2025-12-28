def dec_to_oct(n):
    oct = []
    while n > 0:
        oct.append(n % 8)
        n = n // 8
    oct.reverse()
    return int(''.join(map(str, oct)))

n = int(input())
print(dec_to_oct(n))