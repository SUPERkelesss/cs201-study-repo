def combi_mul(T, nums):
    def backtrack(remain, vis):
        if remain == 1:
            return True
        flag = False
        for num in nums:
            if remain % num == 0 and num not in vis:
                vis.add(num)
                flag = flag or backtrack(remain // num, vis)
                vis.remove(num)
        return flag
    return backtrack(T, set())

if __name__ == '__main__':
    T = int(input())
    nums = list(map(int, input().split()))
    if combi_mul(T, nums):
        print("YES")
    else:
        print("NO")