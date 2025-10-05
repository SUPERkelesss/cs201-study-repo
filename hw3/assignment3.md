# Assignment #3: Stack, DP & Backtracking

Updated 2226 GMT+8 Sep 22, 2025

2025 fall, Complied by <mark>陈涵绅 2400011768</mark>

---

### 1078: Bigram分词

https://leetcode.cn/problems/occurrences-after-bigram/

思路：

先`.split`拆成序列，然后一个一个查找应该就可以了

代码：

```python
class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> List[str]:
        string = text.split(" ")
        i = 0
        result = []
        while i<len(string)-2:
            if string[i] == first:
                if string[i+1] == second:
                    result.append(string[i+2])
                    i +=1
                else:
                    i+=1
            else:
                i +=1
        
        return result
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark> 竟然是0ms？！

<img src="assignment3.assets/image-20251005234832515.png" alt="image-20251005234832515" style="zoom:33%;" />

---

### 283.移动零

stack, two pinters, https://leetcode.cn/problems/move-zeroes/


思路：

典中典快慢指针，快指针扫到0直接替换慢指针然后慢指针+1

代码：

```python
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        ri = 0
        le = 0
        while ri<len(nums):
            if(nums[ri] != 0):
                nums[le] = nums[ri]
                ri+=1
                le+=1
            else:
                ri+=1
        while le<len(nums):
            nums[le] = 0
            le+=1
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment3.assets/image-20251005235804600.png" alt="image-20251005235804600" style="zoom: 50%;" />

---

### 20.有效的括号

stack, https://leetcode.cn/problems/valid-parentheses/

思路：

直接就是一个栈的运用啊，所有左括号全部入栈，之后看到右括号`.pop`出来比对就行。尽管如此还是出了很多问题：

1. 上来就把比较条件写反了。耻辱啊！
2. 没有考虑pop为空的情况，有error
3. 即使通过了但还是觉得程序写的很冗长，让AI帮忙优化了一下

代码（优化前）：

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char == '(' or char == '[' or char == '{':
                stack.append(char)
            else:
                if stack == []: #栈是否为空
                    return False
                else:
                    compare = stack.pop()
                if (compare == '(' and char == ')') or (compare == '[' and char == ']') or (compare == '{' and char == '}'):
                    pass
                else:
                    return False
        if stack == []: #检测是否所有元素均出栈
            return True
        else:
            return False
```

（优化后）wok，9行就写完了，学到了可以用字典mapping处理映射：

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {')': '(', ']': '[', '}': '{'}
        
        for char in s:
            if char in mapping:  # 如果是右括号
                if not stack or stack.pop() != mapping[char]: #条件可以合并
                    return False
            else:  # 如果是左括号
                stack.append(char)
        
        return not stack #简便的检验是否栈空
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment3.assets/image-20251006001405396.png" alt="image-20251006001405396" style="zoom:33%;" />

---

### 118.杨辉三角

dp, https://leetcode.cn/problems/pascals-triangle/

思路：

开一个二维数组就行了（`numRows`最多就30），每行元素第一行和最后一行都是1，下一行可以用上一行求。第一行单独挑出来。（感觉用cpp写更严谨）

代码：

```python
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        result = []
        if numRows == 0:
            return []
        for row in range(numRows):
            row_nums = [1] * (row+1)
            if row > 1: #这行删掉执行时间立圣4ms
                for dig in range(1, row):
                    row_nums[dig] = result[row-1][dig-1] + result[row-1][dig]
            result.append(row_nums)
        return result

```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment3.assets/image-20251006004255237.png" alt="image-20251006004255237" style="zoom:33%;" />

---

## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025fall每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

继续看LLM，这几天没弄什么算法方面的东西但是突然对网站很感兴趣，补习了一下git bash的用法，顺便用github-page + mkdocs写了一个网页出来（虽然修饰真的花了很多时间），后面又尝试vercel代理，总之搞了一堆乱七八糟的东西大概了解了一点相关知识吧。过几天把手上的笔记整成md传上去。[kelesss.art](kelesss.art)

