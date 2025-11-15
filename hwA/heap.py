class min_heap:
    def __init__(self):
        self.items = []
    def size(self):
        return len(self.items)
    def left(self, i):
        return 2 * i + 1
    def right(self, i):
        return 2 * i + 2
    def parent(self, i):
        return (i - 1) // 2
    def push(self, val):
        self.items.append(val)
        self.sift_up(self.size() - 1)
    def sift_up(self, i):
        while True:
            p = self.parent(i)
            if p<0 or self.items[p] < self.items[i]:
                break
            self.items[i], self.items[p] = self.items[p], self.items[i]
            i = p
    def pop(self):
        self.items[0], self.items[-1] = self.items[-1], self.items[0]
        poping = self.items.pop()
        self.sift_down(0)
        return poping
    def sift_down(self, i):
        while True:
            left = self.left(i)
            right = self.right(i)
            ma = i
            if left < self.size() and self.items[left] < self.items[ma]:
                ma = left
            if right < self.size() and self.items[right] < self.items[ma]:
                ma = right
            if ma == i:
                break
            self.items[i], self.items[ma] = self.items[ma], self.items[i]
            i = ma

queries = int(input())
heap = min_heap()
for _ in range(queries):
    req = list(map(int, input().split()))
    if req[0] == 1:
        heap.push(req[1])
    if req[0] == 2:
        print(heap.pop())