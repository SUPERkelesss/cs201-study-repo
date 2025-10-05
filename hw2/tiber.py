def tiber(n):
    if n==0 :
        return 0
    if n==1 :
        return 1
    if n==2 :
        return 1
    return tiber(n-1) + tiber(n-2) + tiber(n-3)

n = int(input())
print(tiber(n))