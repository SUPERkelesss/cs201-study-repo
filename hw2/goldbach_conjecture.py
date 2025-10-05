def isprime(num):
    count = 2
    if num<2:
        return False
    if num==2:
        return True
    if num%2 == 0:
        return False
    while count^2 <= num:
        if num%count==0:
            return False
        else:
            count+=11
    return True

sum = int(input())
a=2
while a<(sum/2) :
    b = sum-a
    if (isprime(a)) and (isprime(b)):
        break
    else:
        a+=1

print(a,b)