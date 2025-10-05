def fajomonth(minimum,costs):
    count = 1
    accum = 0
    for num in costs:
        if accum + num <= minimum:
            accum += num
        else:
            accum = num
            count += 1
    return count

N,M = map(int, input().split( ))
costs = []
r = 0
for i in range(N):
    costs.append(int(input()))

l = max(costs)
r = sum(costs) + 1

while r>l :
    mid = (r+l)//2
    if M<fajomonth(mid, costs):
        l = mid + 1
    else:
        r = mid

print(r)