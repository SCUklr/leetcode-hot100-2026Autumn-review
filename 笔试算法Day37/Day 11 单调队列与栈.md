# Day 11 单调队列与栈

## 原理与模板

### 单调栈（Monotonic Stack）
**核心思想**：  
维护一个栈，栈中元素（通常存索引）保持单调性（递增或递减）。通过栈来快速找到每个元素左侧/右侧第一个满足条件（更大/更小）的元素。  
每个元素最多进栈、出栈一次，时间复杂度 O(n)。

**常见场景**：  
- 下一个更大/更小元素  
- 上一个更大/更小元素  
- 贡献法计算（如矩形面积、股票跨度等）

**模板（从右到左找右侧第一个更大元素）**：
```python
result = [-1] * n          # 答案数组，初始 -1
stack = []                 # 单调栈，存索引，维护 a[索引] 严格递减

for i in range(n-1, -1, -1):       # 从右到左遍历
    while stack and a[stack[-1]] <= a[i]:  # 弹出所有 ≤ 当前值的（被打败）
        stack.pop()
    if stack:                     # 剩下的栈顶就是右侧第一个更大
        result[i] = stack[-1]
    stack.append(i)               # 当前索引入栈
```

**变形**：
- 找下一个更小：把 `<=` 改成 `<`，栈维护递增
- 找左侧第一个更大：从左到右遍历，栈维护递增，while 条件相应调整

### 单调队列（Monotonic Queue）
**核心思想**：  
类似单调栈，但用双端队列（deque）维护窗口内的单调性。同时支持从队首删除过期元素。常用于滑动窗口问题。

**常见场景**：  
- 滑动窗口最大/最小值  
- 滑动窗口内满足某种条件的贡献

**模板（滑动窗口最大值）**：
```python
from collections import deque

result = []
queue = deque()  # 单调队列，存索引，维护 a[索引] 严格递减（队首最大）

for i in range(n):
    # 1. 删除队首过期的（不在当前窗口）
    if queue and queue[0] <= i - k:
        queue.popleft()
    
    # 2. 删除队尾被当前值打败的（包括相等，保持严格）
    while queue and a[queue[-1]] <= a[i]:
        queue.pop()
    
    # 3. 当前索引入队
    queue.append(i)
    
    # 4. 窗口满了，取队首作为最大值
    if i >= k - 1:
        result.append(a[queue[0]])
```

**关键点**：队列中始终保持当前窗口的潜在最大值候选，队首即答案。

## 三道题解法

### 题1：下一个更大元素（一）
**题目描述**：  
给定数组，求每个元素右侧第一个严格更大的元素的索引（下标从0开始），不存在返回 -1。

**样例**：  
输入：  
3  
12 3 24  
输出：2 2 -1

**解法（单调栈）**：
```python
n = int(input())
a = list(map(int, input().split()))

result = [-1] * n          # 答案数组，初始全为 -1
stack = []                 # 单调栈，只存索引，维护严格递减

# 从右到左遍历（先处理右侧）
for i in range(n-1, -1, -1):
    # 弹出所有 ≤ 当前 a[i] 的索引（这些元素不可能成为任何左侧元素的“下一个更大”）
    while stack and a[stack[-1]] <= a[i]:
        stack.pop()
    
    # 如果栈不空，栈顶索引对应的值就是右侧第一个 > a[i] 的
    if stack:
        result[i] = stack[-1]
    
    # 当前索引入栈，供左侧元素使用
    stack.append(i)

print(" ".join(map(str, result)))
```

### 题2：下一个更大元素（二）——权重版
**题目描述**：  
给定数组，每个元素的“权重”为该数十六进制表示中各位数字之和（a=10, b=11,...,f=15）。求每个元素右侧第一个权重严格更大的元素的索引，不存在返回 -1。

**样例**：  
输入：  
3  
12 3 24  
输出：-1 2 -1  
（权重：12→c=12, 3→3=3, 24→18→1+8=9）

**解法（单调栈 + 权重预处理）**：
```python
n = int(input())
a = list(map(int, input().split()))

# 步骤1：预处理权重（原地修改 a 为权重）
for i in range(n):
    weight = 0
    temp = a[i]
    while temp > 0:
        weight += temp % 16          # 取最低位（十六进制一位）
        temp //= 16
    a[i] = weight                    # 用权重覆盖原值（节省空间）

result = [-1] * n
stack = []

# 步骤2：单调栈，同题1（现在比较的是权重）
for i in range(n-1, -1, -1):
    while stack and a[stack[-1]] <= a[i]:
        stack.pop()
    if stack:
        result[i] = stack[-1]
    stack.append(i)

print(" ".join(map(str, result)))
```

### 题3：滑动窗口最大值（LeetCode 239）
**题目描述**：  
给定数组 a 和窗口大小 k，求每个长度为 k 的滑动窗口中的最大值。

**样例**：  
输入：  
8 3  
1 3 -1 -3 5 3 6 7  
输出：3 3 5 5 6 7

**解法（单调队列）**：
```python
from collections import deque

n, k = map(int, input().split())
a = list(map(int, input().split()))

result = []                        # 存放每个窗口的最大值
queue = deque()                    # 单调队列，只存索引，队首最大

for i in range(n):
    # 1. 删除队首过期的索引（已滑出窗口）
    if queue and queue[0] <= i - k:
        queue.popleft()
    
    # 2. 删除队尾所有 ≤ 当前值的索引（被当前值打败，包括相等）
    while queue and a[queue[-1]] <= a[i]:
        queue.pop()
    
    # 3. 当前索引入队
    queue.append(i)
    
    # 4. 当窗口长度达到 k 时，队首就是当前窗口最大值
    if i >= k - 1:
        result.append(a[queue[0]])

print(" ".join(map(str, result)))
```

这些就是今天的核心内容！单调栈和单调队列是处理“下一个XX”和“滑动窗口XX”的神器，多刷几道类似题就能彻底掌握。加油，JOHN！有不懂的随时问我。