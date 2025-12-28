import heapq

def mid_of_array(arr):
    n = len(arr)
    minheap = []
    maxheap = []
    heapq.heappush(maxheap, -1 * arr[0])
    print(-1 * maxheap[0])
    for i in range(1, n):
        if arr[i] > -1 * maxheap[0]:
            heapq.heappush(minheap, arr[i])
        else:
            heapq.heappush(maxheap, -1 * arr[i])
        if len(minheap) > len(maxheap):
            t = heapq.heappop(minheap)
            heapq.heappush(maxheap, -1 * t)
        elif len(maxheap) > len(minheap) + 1:
            t = heapq.heappop(maxheap)
            heapq.heappush(minheap, -1 * t)
        if i%2 == 0:
            print(-1 * maxheap[0])

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    mid_of_array(arr)