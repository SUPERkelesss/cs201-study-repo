import sys
import heapq


def solve():
    input_data = sys.stdin.read().strip().split()
    t = int(input_data[0])
    idx = 1
    results = []
    for _ in range(t):
        m = int(input_data[idx])
        idx += 1
        n = int(input_data[idx])
        idx += 1
        sequences = []
        for __ in range(m):
            seq = list(map(int, input_data[idx:idx + n]))
            idx += n
            seq.sort()
            sequences.append(seq)

        # 初始 sums 是第一个序列
        sums = sequences[0][:n]

        for k in range(1, m):
            seq = sequences[k]
            # 多路归并
            heap = []
            for i in range(n):
                heapq.heappush(heap, (sums[i] + seq[0], i, 0))

            new_sums = []
            for _ in range(n):
                val, i, j = heapq.heappop(heap)
                new_sums.append(val)
                if j + 1 < n:
                    heapq.heappush(heap, (sums[i] + seq[j + 1], i, j + 1))
            sums = new_sums

        results.append(" ".join(map(str, sums)))

    print("\n".join(results))


if __name__ == "__main__":
    solve()