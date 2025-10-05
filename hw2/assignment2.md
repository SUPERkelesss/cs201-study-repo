# Assignment #2: DSA & OOP

Updated 1748 GMT+8 Sep 15, 2025

2025 fall, Complied by <mark>陈涵绅 2400011768</mark>

## 1. 题目

### 20742: 泰波拿契數

http://cs101.openjudge.cn/practice/20742/

思路：

一眼递归，感觉就是斐波那契数列加强版，处理好边界条件一概不难

代码：

```python
def tiber(n):
    if n==0 :
        return 0
    if n==1 :
        return 1
    if n==2 :
        return 1
    return tiber(n-1) + tiber(n-2) + tiber(n-3)

n = int(input())
print(tiber(n))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment2.assets/image-20251004174205612.png" alt="image-20251004174205612" style="zoom:50%;" />

---

### 58A. Chat room

greedy/strings, 1000, http://codeforces.com/problemset/problem/58/A


思路：

当然可以贪心一个一个匹配，不过讲了正则就用吧。代码意外简单。

代码：

```python
import re

sen = input()
print("YES" if re.match(".*h.*e.*l.*l.*o",sen) else "NO")
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

![image-20251004181640721](assignment2.assets/image-20251004181640721.png)

---

### 118A. String Task

implementation/strings, 1000, http://codeforces.com/problemset/problem/118/A

思路：

继续正则替换，考虑用`re.sub`解决，顺便熟悉一下正则分组的写法

代码：

```python
import re

s = input()
s = s.lower()
s = re.sub(r'[aeiouy]', '', s)
s = re.sub(r'(.)', r'.\1', s)

print(s)
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

![image-20251005002727780](assignment2.assets/image-20251005002727780.png)

---

### 22359: Goldbach Conjecture

http://cs101.openjudge.cn/practice/22359/

思路：

定义`isprime`，然后挨个查就行了，除了优化质数的算法外暂时想不到什么其他好算法

代码：

```python
def isprime(num):
    count = 2
    if num<2:
        return False
    if num==2:
        return True
    if num%2 == 0:
        return False
    while count^2 <= num:
        if num%count==0:
            return False
        else:
            count+=11
    return True

sum = int(input())
a=2
while a<(sum/2) :
    b = sum-a
    if (isprime(a)) and (isprime(b)):
        break
    else:
        a+=1

print(a,b)
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment2.assets/image-20251005010035931.png" alt="image-20251005010035931" style="zoom:33%;" />

---

## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025fall每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

时间关系就做了前4题，感觉还是比较简单，稍微额外了解了一下正则表达式语法，以及LLM看了第二章

算法继续刷了二分查找相关（边值条件写清楚），稍微看了有关单调序列的东西（Leetcode滑动窗口最大值）



