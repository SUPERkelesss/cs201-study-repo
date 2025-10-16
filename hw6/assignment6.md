# Assignment #6: 链表、栈和排序

Updated 2143 GMT+8 Oct 13, 2025

2025 fall, Complied by <mark>陈涵绅 2400011768</mark>



## 1. 题目

### E24588: 后序表达式求值

> Stack, <http://cs101.openjudge.cn/practice/24588/>

思路：

经典的计算机求算式思路，题目已经给定后序表达式了，只需要依次压栈数字，出现符号运算再压栈就行了。

注意出栈两次和运算的先后顺序！！！

代码：

```python
def reverse_notation_value():
    series = input().split() #读入
    for index in range(len(series)):
        try:
            series[index] = float(series[index])
        except:
            pass #过滤运算符并转化浮点数
    stack = []
    for element in series:
        if type(element) == float:
            stack.append(element) #数字压栈
        else:
            a = stack.pop()
            b = stack.pop()
            if element == '+':
                stack.append(a+b)
            elif element == '-':
                stack.append(b-a)
            elif element == '*':
                stack.append(a*b)
            elif element == '/':
                stack.append(b/a) #运算符出栈运算
    return '{:.2f}'.format(stack[0])

n = int(input())
for _ in range(n):
    print(reverse_notation_value())
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment6.assets/image-20251015011209041.png" alt="image-20251015011209041" style="zoom:50%;" />

改进代码：

```python
def reverse_notation_value():
    stack = []
    for element in input().split():
        if element in '+-*/':
            a, b = stack.pop(), stack.pop()
            stack.append(str(eval(b + element + a))) #可以直接使用eval代替条件判断，甚至不用化浮点数
        else:
            stack.append(element)
    return f'{float(stack[0]):.2f}'

n = int(input())
for _ in range(n):
    print(reverse_notation_value())
```

---

### M234.回文链表

> linked list, <https://leetcode.cn/problems/palindrome-linked-list/>

<mark>请用快慢指针实现</mark> `O(1)` 空间复杂度。


思路：

`O(1)`空间复杂度和`O(n)`时间复杂度一眼用指针解决，但很可惜是单向链表没法用头尾指针。只能考虑沿单向移动的指针。

但是要先找到链表的中心点，尝试快指针移动两倍快于慢指针，这样快指针指向`None`的时候慢指针就指向中间，这里需要用奇偶性考虑。

之后调转后半部分链表

这样第二步结束后相当于两头向中间扫描，如果都相等就是`True`

代码：

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head:
            return True

        fs = head
        sl = head
        while fs.next and fs.next.next:
            fs = fs.next.next
            sl = sl.next

        if fs.next:
            half_end = sl
            half_start = sl.next
        else:
            half_end = sl
            half_start = sl

        prev = None
        cur = half_start
        while cur:
            next_temp = cur.next
            cur.next = prev
            prev = cur
            cur = next_temp

        le = head
        ri = prev

        while ri:
            if le.val != ri.val:
                return False
            else:
                le = le.next
                ri = ri.next
        return True
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment6.assets/image-20251015131254615.png" alt="image-20251015131254615" style="zoom:50%;" />

---

### M27217: 有多少种合法的出栈顺序

> <http://cs101.openjudge.cn/practice/27217/>

思路：

其实就是卡塔兰数问题，但是上限惊人的大。先试试简单递归？

第一代代码：

```python
from math import factorial
def legal_pop_num(n):
    if n==0:
        return 0
    def legal_count(stack, remain):
        if remain == 0:
            return 1
        elif stack==0:
            return legal_count(stack+1, remain-1)
        else:
            return legal_count(stack+1, remain-1) + legal_count(stack-1, remain)
    return(legal_count(0, n))

print(legal_pop_num(int(input())))
```

<img src="assignment6.assets/image-20251015175137240.png" alt="image-20251015175137240" style="zoom:50%;" />

woc，直接喜提TLE了。尝试用dp化简一下？

第二代代码：

```python
from math import factorial
def legal_pop_num(n):
    if n==0:
        return 0
    mapping = {}
    def legal_count(stack, remain):
        if remain == 0:
            return 1
        elif stack==0:
            return query(stack+1, remain-1)
        else:
            return query(stack+1, remain-1) + query(stack-1, remain)
    def query(stack, remain):
        if (stack, remain) in mapping:
            return mapping[(stack, remain)]
        result = legal_count(stack, remain)
        mapping[(stack, remain)] = result
        return result
    return(legal_count(0, n))

print(legal_pop_num(int(input())))
```

<img src="assignment6.assets/image-20251015174923099.png" alt="image-20251015174923099" style="zoom:50%;" />

好家伙，迭代超深度了。气死了。不用递归了。还是直接套公式吧。

```python
from math import factorial
def legal_pop_num(n):
    if n==0:
        return 0
    # mapping = {}
    # def legal_count(stack, remain):
    #     if remain == 0:
    #         return 1
    #     elif stack==0:
    #         return query(stack+1, remain-1)
    #     else:
    #         return query(stack+1, remain-1) + query(stack-1, remain)
    # def query(stack, remain):
    #     if (stack, remain) in mapping:
    #         return mapping[(stack, remain)]
    #     result = legal_count(stack, remain)
    #     mapping[(stack, remain)] = result
    #     return result
    # return(legal_count(0, n)) #递归写出来不能用
    result = 1
    for i in range(1, n+1):
        result = result*(4*i-2)//(i+1)
    return result

print(legal_pop_num(int(input())))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment6.assets/image-20251015184909734.png" alt="image-20251015184909734" style="zoom:50%;" />

---

### M24591:中序表达式转后序表达式

> <http://cs101.openjudge.cn/practice/24591/>

思路：

算是第一题的一个补充，需要把中序表达式转成后序表达式，也是计算机算式的一个补充。同样利用栈方法：

数字应该直接输出（不改变顺序）

符号分为+-，*/，()三类（优先级从小到大）

类似括号匹配，左括号碰到就入栈，之后有右括号就不断出栈到左括号

碰到*/弹出所有\*/后直接入栈，碰到+-先把+-\*/弹出来再入栈

（输入也特别烦人）

代码

```python
def mid_to_reverse(array):
    stack = []
    result = []
    for elem in array:
        if elem == ')':
            while stack[-1] != '(':
                result.append(stack.pop())
            stack.pop()
        elif elem in '*/':
            while stack and stack[-1] in '*/':
                result.append(stack.pop())
            stack.append(elem)
        elif elem in '+-':
            while stack and stack[-1] in '+-*/':
                result.append(stack.pop())
            stack.append(elem)
        elif elem in '(':
            stack.append(elem)
        else:
            result.append(elem)
    while stack:
        result.append(stack.pop())
    return result

n = int(input())
for _ in range(n):
    equa = input()
    array = []
    temp = ''
    for elem in equa:
        if elem in '+-*/()':
            if temp:
                array.append(temp)
            array.append(elem)
            temp = ''
        elif elem == ' ':
            pass
        else:
            temp += elem
    if temp:
        array.append(temp)
    print(' '.join(mid_to_reverse(array)))
```

<mark>（至少包含有"Accepted"）</mark>

<img src="assignment6.assets/image-20251015195456421.png" alt="image-20251015195456421" style="zoom:50%;" />

---

### M02299:Ultra-QuickSort

> merge sort, <http://cs101.openjudge.cn/practice/02299/>

思路：

我勒个五十万啊，只能试试二分`O(nlogn)`了。显而易见这里交换的次数应该和正确匹配的数字数正相关。

算法上应该和归并排序相似

代码

```python
#%%
def swap_count(arr, le, mid, ri):
    temp = [0] * (ri - le + 1)
    i,j,k = le, mid+1, 0
    count = 0
    while i<=mid and j <= ri:
        if arr[i] <= arr[j]:
            temp[k] = arr[i]
            i+=1
        else:
            temp[k] = arr[j]
            j+=1
            count += mid - i + 1
        k+=1
    
    while i<= mid:
        temp[k] = arr[i]
        i += 1
        k += 1
    
    while j<= ri:
        temp[k] = arr[j]
        j += 1
        k += 1

    for i in range(le,ri+1):
        arr[i] = temp[i-le]
    
    return count

def merge_sort(arr, le, ri):
    count = 0
    if le < ri:
        mid = (le + ri) // 2
        count += merge_sort(arr, le, mid)
        count += merge_sort(arr, mid+1, ri)
        count += swap_count(arr, le, mid, ri)
    return count

#%%

while True:
    n = int(input())
    if n == 0:
        break
    else:
        arr = []
        for _ in range(n):
            arr.append(int(input()))
        print(merge_sort(arr, 0, n-1))


```



<mark>（至少包含有"Accepted"）</mark>

<img src="assignment6.assets/image-20251016155637539.png" alt="image-20251016155637539" style="zoom:50%;" />

---

## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025fall每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

作业难度相对比较大，有一些感觉就是考察看没看过这类题型的。

练习了一些dp的题目。
