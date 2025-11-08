def min_new_int(num: int, k: int)-> int:
    raw_list = list(map(int, str(num)))
    stack = [raw_list.pop(0)]
    for item in raw_list:
        if item > stack[-1] or k==0:
            stack.append(item)
        else:
            while stack and k>0:
                if stack[-1] <= item:
                    break
                stack.pop()
                k -= 1
            stack.append(item)
    for _ in range(k):
        stack.pop()
    return int("".join(map(str, stack)))

n = int(input())
for _ in range(n):
    num, k = map(int, input().split())
    print(min_new_int(num, k))