# Assignment #5: cs201 Mock Exam寒露第三天

Updated 1913 GMT+8 Oct 10, 2025

2025 fall, Complied by <mark>陈涵绅 2400011768</mark>

## 1. 题目

### E29952: 咒语序列

> Stack, http://cs101.openjudge.cn/practice/29952/

思路：

似乎是经典的括号入栈问题的改版，题目条件限制的相对比较松，想想有没有O(n)的算法。

尝试正常的栈思路遇到问题，好像匹配比较困难，存在中途变卦的可能性。所以只能统计中间的索引的差值。

注意每次闭合后都需要检验是否和上一个子串连续。但这样也太麻烦了。仔细想想好像只需要减去stack里栈顶元素的值就行了（不用pop）

还存在栈空的情况，那开始要压一个栈

代码：

```python
spell = input()
max = 0
stack = [-1]

for index in range(len(spell)):
    if spell[index] == '(':
        stack.append(index)
    else:
        if len(stack)>1:
            stack.pop()
            length = index - stack[-1]
            if length>max:
                max = length
        else:
            stack = [index]

print(max)
```



代码运行截图 <mark>（至少包含有"Accepted"）</mark>

![image-20251013170033204](assignment5.assets/image-20251013170033204.png)

---

### M01328: Radar Installation

> greedy, http://cs101.openjudge.cn/practice/01328/

思路：

上来就是一个很烦的数据接收。。。

注意到雷达只能在x轴上放，因此只要y坐标大于|d|就无解。由于是顺序滑动，并且每一个都要匹配，很容易想到贪心算法。

对于每一个值，找到可以放置雷达的区间，然后就变成区间覆盖问题了。

代码：

```python
from math import sqrt

def radar_num():
    n, d = map(int,input().split())
    if (n==0) and (d==0):
        raise EOFError
    island_pos = []
    for _ in range(n):
        x, y = map(int, input().split())
        island_pos.append((x,y))
    #数据读入结束
    radar_pos = []
    for x,y in island_pos:
        if y>d:
            return -1
        else:
            le = x - sqrt(d**2 - y**2)
            ri = x + sqrt(d**2 - y**2)
            radar_pos.append((le,ri))

    radar_pos.sort(key = lambda x: x[1])
    count = 1
    ptr = radar_pos[0][1]
    for le,ri in radar_pos:
        if ptr>= le:
            pass
        else:
            count += 1
            ptr = ri
    
    return count

index = 1
while True:
    try:
        n = radar_num()
        print(f"Case {index}: {n}")
        index += 1
        input()
    except:
        break

```



代码运行截图 <mark>（至少包含有"Accepted"）</mark>

![image-20251013200006740](assignment5.assets/image-20251013200006740.png)



### M02754: 八皇后

> dfs, http://cs101.openjudge.cn/practice/02754/

思路：

八皇后属于经典的递归+回溯问题了，这里无非就是加了一个查询的步骤。

代码：

```python
def solution():
    solutions = []
    board = [-1]*8

    def check(row, col):
        for prev_row in range(row):
            prev_col = board[prev_row]
            if prev_col == col:
                return False
            if prev_row - prev_col == row - col:
                return False
            if prev_row + prev_col == row + col:
                return False
        return True

    def queen(num):
        if num == 8:
            r_board = [x+1 for x in board]
            solutions.append(''.join(map(str,r_board)))
            return
        for col in range(8):
            if check(num, col):
                board[num] = col
                queen(num+1)
                board[num] = -1
        
    queen(0)
    return solutions

serie = solution()
query_total = int(input())
for _ in range(query_total):
    print(serie[int(input())-1])


```



代码运行截图 <mark>（至少包含有"Accepted"）</mark>

![image-20251013212848411](assignment5.assets/image-20251013212848411.png)

---

### M25570: 洋葱

matrices, http://cs101.openjudge.cn/practice/25570/

思路：

按着题目所给的思路来应该没问题，需要注意的是奇偶性的判断。

代码：

```python
covers = int(input())
onion = []
for _ in range(covers):
    row = list(map(int, input().split()))
    onion.append(row)

max_sum = 0
for cover in range(covers//2):
    summ = 0
    summ += sum([onion[cover][x] for x in range(cover, covers-cover-1)])
    summ += sum([onion[covers - cover -1][x] for x in range(covers-cover-1, cover, -1)])
    summ += sum([onion[x][covers - cover -1] for x in range(cover, covers-cover-1)])
    summ += sum([onion[x][cover] for x in range(covers-cover-1, cover, -1)])
    if summ > max_sum:
        max_sum = summ

if (covers%2 == 1) and (onion[covers//2][covers//2] > max_sum):
    max_sum = onion[covers//2][covers//2]

print(max_sum)
```



代码运行截图 <mark>（至少包含有"Accepted"）</mark>

![image-20251013224917882](assignment5.assets/image-20251013224917882.png)



---



## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025fall每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

感觉月考有的题（对我的）思考量还是太大，没有什么优化的想法，中间有一次期中考试导致国庆后基本来不及刷题目……下周继续刷leetcode以及选做吧。



