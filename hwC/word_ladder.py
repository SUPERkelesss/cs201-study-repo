from collections import defaultdict, deque

def shortestPath(words, start, end):
    graph = defaultdict(list)
    word_set = set(words)

    def if_edge(word1, word2):
        flag = 1
        word1_l = list(word1)
        word2_l = list(word2)
        for index in range(4):
            if word1_l[index] != word2_l[index]:
                flag -= 1
            if flag<0:
                return False
        return True

    for word in words:
        chars = list(word)
        for i in range(4):
            original = chars[i]
            for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz':
                if c != original:
                    chars[i] = c
                    neighbor = ''.join(chars)
                    if neighbor in word_set:
                        graph[word].append(neighbor)
            chars[i] = original

    def bfs(start, end):
        queue = deque([start])
        is_visited = {start}
        parent = {start: None}
        while queue:
            size = len(queue)
            for _ in range(size):
                word = queue.popleft()
                if word == end:
                    path = []
                    cur = word
                    while cur is not None:
                        path.append(cur)
                        cur = parent[cur]
                    return " ".join(path[::-1])
                for next in graph[word]:
                    if next not in is_visited:
                        queue.append(next)
                        parent[next] = word
                        is_visited.add(next)
        return "NO"
    return bfs(start, end)

n = int(input())
words = []
for _ in range(n):
    words.append(input())
start, end = input().split()
print(shortestPath(words, start, end))