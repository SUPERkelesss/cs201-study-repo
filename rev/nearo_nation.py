def paths_can_be_divide(nums, M):
    n = len(nums)
    N = len(nums[0])
    dp = [[[0] * M for _ in range(n)] for _ in range(N)]
    for idx, row in enumerate(nums):
        for ridx, num in enumerate(row):
            if idx == 0:
                dp[ridx][idx][num % M] = 1
            elif idx == n - 1:
                for res, count in enumerate(dp[ridx][idx - 1]):
                    if count > 0:
                        dp[ridx][idx - 1][(num + res) % M] = res
            else:
                for res, count in enumerate(dp[ridx][idx - 1]):
                    if count > 0:
                        for way in range(N):
                            dp[way][idx][(num + res) % M] += count
    return sum([dp[i][n - 1][0] for i in range(N)])

if __name__ == '__main__':
    N, L, M = map(int, input().split())
    nums = []
    nums.append(list(map(int, input().split())))
    hidden_layers = list(map(int, input().split()))
    nums += [hidden_layers] * (L-1)
    nums.append(list(map(int, input().split())))
    print(paths_can_be_divide(nums, M))

