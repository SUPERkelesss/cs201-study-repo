import heapq
from collections import deque
from typing import List


class mid_heap:
    def __init__(self):
        self.max_heap = []
        self.min_heap = []
        self.delete = {}
    def balance_factor(self):
        return len(self.min_heap) - len(self.max_heap)
    def balance(self):
        if self.balance_factor() > 1:
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))
        elif self.balance_factor() < 0:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
    def clean(self):
        return
    def pop(self, val):
        if val in self.delete:
            self.delete[val] += 1
        else:
            self.delete[val] = 1
    def push(self, val):
        if not self.min_heap:
            self.min_heap.append(val)
        elif val < self.min_heap[0]:
            self.max_heap.append(-val)
        else:
            self.min_heap.append(val)
        self.balance()
    def mid(self):
        self.clean()
        if self.balance_factor() == 0:
            return (self.min_heap[0] - self.max_heap[0])/2
        else:
            return self.min_heap[0]

def mid_query(self, accounts: List[List[int]]):
    history = [mid_heap()]
    for account in accounts:
        if account[0] == 'add':
            cur = history[-1]
            cur.push(account[1])
            history.append(cur)
        if account[0] == 'del':
            cur = history
        if account[0] == 'query':
            return

if __name__ == '__main__':
    n = int(input())
    accounts = []
    queue = deque()
    for _ in range(n):
        account = list(input().split())
        if len(account) == 2:
            account[1] = int(account[1])
        accounts.append(account)
    mid_query(accounts)