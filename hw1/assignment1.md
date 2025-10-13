# Assignment #1: 虚拟机，Shell & 大语言模型

Updated 1745 GMT+8 Sep 8, 2025

2025 fall, Complied by <mark>陈涵绅 化学与分子工程学院</mark>

---

## 1. 题目

### E27653: Fraction类

>  http://cs101.openjudge.cn/pctbook/E27653/
>
>  请练习用OOP方式实现。

思路：

《Python数据结构与算法分析》第一章系列。先定义`class Fraction`，然后为了简便一开始就通过`gcd`约分，之后修改`__add__`定义，然后正常IO就行。话虽如此还是操作一下。顺便注意内部函数`_gcd`的写法

（顺手查了个gcd的简单写法）

代码：

```python
class Fraction:
    def _gcd(self, a, b):
        while b:
            a, b = b, a%b
        return a

    def __init__(self, top, bottom):
        common = self._gcd(top, bottom)
        self.num = top//common
        self.den = bottom//common #自动进行约分，__add__就不用定义了

    def __add__(self, other):
        newnum = self.num*other.den + self.den*other.num
        newden = self.den*other.den
        return Fraction(newnum,newden)
    def __str__(self):
        return str(self.num) + "/" + str(self.den)
    
a, b, c, d = map(int, input().split( ))
f1 = Fraction(a,b)
f2 = Fraction(c,d)
print(f1+f2)
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment1.assets/image-20251003220331480.png" alt="image-20251003220331480" style="zoom:50%;" />

---

### M1760.袋子里最少数目的球

> binary search, https://leetcode.cn/problems/minimum-limit-of-balls-in-a-bag/




思路：咋一看没什么思路，然后临时去补习了一下二分查找，大概明白一点了

所谓二分查找的核心就是**寻找一个只随某个量单调增加/减少的函数**，而不要求这个函数的具体形式，**只需要知道给定点的函数值**，再由于函数的单调性即可通过二分排除

知道这一点就简单了，函数值是**操作的次数**`opr`，自变量是**最大值的最小值**`minimum`，显然最小值越小要操作的次数就要越多，而且`opr`是相对好求的。

我们有：
$$
opr = \sum_i \lceil num_i/minimum \rceil-1
$$


代码：

```python
import math
class Solution:
    def minimumSize(self, nums: List[int], maxOperations: int) -> int:
        l, r = 0, max(nums)+1
        while (r-l) != 1:
            mid = (r+l)//2
            opr = 0
            for balls in nums:
                opr += (math.ceil(balls/mid)-1)
            if maxOperations < opr:
                l = mid
            else:
                r = mid
        return r
```



代码运行截图 <mark>（至少包含有"Accepted"）</mark>

![image-20251003230430291](assignment1.assets/image-20251003230430291.png)

---

### M04135: 月度开销

>  binary search, http://cs101.openjudge.cn/pctbook/M04135/



思路：

还是Binary Search，单调函数关系是**fajo月数**`M`和**最大值的最小值**`minimum`。注意到连续且每天都包含直接上贪心。

（调试了我半天，后面突然意识到count应该从1开始计数，气死我了）

代码：

```python
def fajomonth(minimum,costs):
    count = 1
    accum = 0
    for num in costs:
        if accum + num <= minimum:
            accum += num
        else:
            accum = num
            count += 1
    return count

N,M = map(int, input().split( ))
costs = []
r = 0
for i in range(N):
    costs.append(int(input()))

l = max(costs)
r = sum(costs) + 1

while r>l :
    mid = (r+l)//2
    if M<fajomonth(mid, costs):
        l = mid + 1
    else:
        r = mid

print(r)
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment1.assets/image-20251004000546294.png" alt="image-20251004000546294" style="zoom:33%;" />

---

### M27300: 模型整理

> sortings, AI, http://cs101.openjudge.cn/pctbook/M27300/



思路：一眼写进字典排序，注意B和M的转化

学了一招切片可以加负数`[:-1]`

认识了很多神奇函数

代码：

```python
import re
n = int(input())
models = {}

for i in range(n):
    name, param = input().split("-")
    
    if re.match(".*M",param):
        value = float(param[:-1])
    elif re.match(".*B",param):
        value = float(param[:-1]) * 1000
    
    if name not in models:
        models[name] = []
    
    models[name].append((value, param))

sorted_models = sorted(models.items())

for name, params in sorted_models:
    params.sort(key=lambda x: x[0])
    param_strs = [param for _, param in params]
    print(f"{name}: {', '.join(param_strs)}")
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment1.assets/image-20251004003847621.png" alt="image-20251004003847621" style="zoom:33%;" />

---

### Q5. 熟悉云虚拟机Linux环境与大语言模型（LLM）本地部署

> 本项目包括两个任务：
>
> 1）通过云虚拟机（如 https://clab.pku.edu.cn/ 提供的资源）熟悉Linux系统操作环境。
>
> 2）完成大语言模型（LLM）的本地部署与功能测试。
>
> LLM 部署可选择使用图形化工具（如 LM Studio, https://lmstudio.ai）以简化配置流程，提升部署效率。部署完成后，需对模型进行实际能力测试。
>
> 测试内容包括：从主流在线编程评测平台（如 OpenJudge、Codeforces、LeetCode 或洛谷等）选取若干编程题目，提交由本地部署的 LLM 生成的代码解决方案，并确保其能够通过全部测试用例，获得“Accepted”状态。选题时应避免与已知可被 AI 正确解答的题目重复。当前已确认可通过的 AI 解题列表可参考以下 GitHub 仓库： 
>
> https://github.com/GMyhf/2025spring-cs201/blob/main/AI_accepted_locally.md
>
> 
>
> 请提供你的项目进展，内容应该包括：关键操作步骤的截图以及遇到的技术问题及相应的解决方法。这将有助于全面掌握项目推进情况，并为后续优化与扩展提供依据。
>

1. 之前就研究过一段时间的linux（本地有），所以配置还是比较轻松的。上云主机开了个开箱即用的Ubuntu

![image-20251006160919902](assignment1.assets/image-20251006160919902.png)

（之前在超算平台做的云主机，这里懒得弄美化了）

2. ssh远程连接

![image-20251006163905297](assignment1.assets/image-20251006163905297.png)

3. 连接网关

![image-20251006164804880](assignment1.assets/image-20251006164804880.png)

---

本地部署用了DeepSeek-R1-Distill-Qwen-32B-Q4_K_M.gguf，之前看教程用的all in llm部署，换了lm studio试一下感觉确实很方便。

![image-20251007235900981](assignment1.assets/image-20251007235900981.png)

![image-20251008001518511](assignment1.assets/image-20251008001518511.png)

---

### Q6. 阅读《Build a Large Language Model (From Scratch)》第一章

> 作者：Sebastian Raschka
>
> 请整理你的学习笔记。这应该包括但不限于对第一章核心概念的理解、关键术语的解析、学习过程中的思考与启发，以及尚存的疑问与反思。通过系统梳理，不仅有助于巩固自身理解，也希望为其他学习者提供有价值的参考。
>

LLM（大语言模型）是使用**Transformer**架构的一种**生成式人工智能**

创建LLM的通用过程包括**预训练**和**微调**。LLM的第一个训练阶段也称为**预训练**，由此创建一个初始的预训练LLM，通常称为**基础模型**。在获得预训练的LLM之后，我们可以在带标签的数据上进一步训练LLM，这也被称为**微调**。两种最流行的LLM微调类别是**指令微调**和**分类微调**。

ransformer架构由两个子模块组成：一个**编码器**和一个**解码器**。

**GPT**则专注于原始Transformer架构的解码器部分，专为需要生成文本的任务而设计。这些模型擅长执行**零样本**和**少样本**学习任务。执行模型未经过明确训练的任务的能力被称为**涌现行为**。

---

## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025spring每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

稍微做了做leetcode100题例的前几道题，主要想按模块攻下。这周是哈希和双指针。

1. 哈希
   - 处理的问题：通常是关于计数（例如“有多少组数对”或者“有多少同字母单词”）
   - 方法：其实就是把原来的东西（单词，数组中直接的数，有时候可能是前缀和）映射到一个唯一的整数上，之后通过列表（列表不能开太大就换字典）的方式查找并解决
   - 这类问题通常与输入的顺序没有关联，因此用哈希不需要排序（除非前缀和相关）
2. 双指针
   - 左右指针：左右端向中间逼近，二分法实际上用到了类似的思想
   - 快慢指针：移动0，通常涉及到序列的复写，省空间复杂度
   - 滑动窗口：通常是“连续n个”的问题
   - 特别神秘的接雨水问题



