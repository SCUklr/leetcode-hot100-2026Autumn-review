# Day 21 线性DP

```python
# 跳挑棋
N = int(input())
M = [0] + list(map(int, input().split()))
score = [0] * (N + 1)
score[1] = M[1]
for i in range(2, N + 1):
  # 相当于看所在的数字和两格前的数字之和 是不是比前一个更大
  score[i] = max(score[i - 2] + M[i], score[i - 1])
print(score[N])

```



```python
# 改造输入格式：
import sys
input_data = sys.stdin.read().split()
n = int(input_data[0])

a = [0] + list(map(int, input_data[1:]))

# 先构建一个斐波那契数列
fibs = []
f1, f2 = 1, 2 # 减少重复步数 1
fibs.append(f1)
while f2 <= n:
  fibs.append(f2)
  f1, f2 = f2, f1 + f2

# DP
dp = [-float('inf')] * (n + 1)
dp[1] = a[1] # 起始点分数设置

# i 是你当前想去的格子，f 是你这一跳的步长。i - f 就是你跳跃前的起点。
for i in range(2, n + 1):
  for f in fibs:
    if i - f < 1:
      break
    if dp[i - f] != -float('inf'):
      dp[i] = (dp[i] if dp[i] > dp[i - f] + a[i] else dp[i - f] + a[i])

print(dp[n])



```



```python
n = int(input())
l = [0] + list(map(int, input().split()))

dp = [0] * (n + 1)
dp[1] = l[1]

res = -float('inf')
for i in range(1, n + 1):
  # 说白了就是先比较前一个数的时候的总和是多少 大于0就继续加 小于0就把这位变成0
  dp[i] = max(dp[i - 1], 0) + l[i]
  res = max(res, dp[i])
  
print(res)


```

## 1. 动态规划三要素

动态规划通常用于解决最优解问题，其核心在于将复杂问题拆解为重叠的子问题 。在编写代码前，必须明确以下三个要素：

- **状态定义 (`dp[i]`)**：明确 `dp[i]` 代表的具体含义（例如：到达第 $i$ 个位置时的最大分数） 。
- **状态初始化**：确定基础情况的值（起始点），这是递推的起点（例如：`dp[1] = a[1]`） 。
- **状态转移方程**：描述如何从已知的子问题状态推导出当前状态（例如：`dp[i] = dp[i-step] + score`） 。

## 2. 线性 DP 通用代码模板

对于大多数线性跳跃或序列问题，代码结构如下：

```python
# 1. 输入处理
n = int(input())
weights = list(map(int, input().split()))

# 2. 定义 DP 数组并初始化极小值（求最大值时）或 0
dp = [-float('inf')] * (n + 1)
dp[1] = weights[0]  # 初始化起始状态

# 3. 线性遍历状态更新
for i in range(2, n + 1):
    # 根据题目规则找到所有可能的“上一步”来源 j
    # dp[i] = max(dp[j1], dp[j2], ...) + weights[i-1]
    pass
```

------

## 3. 今日题目汇总

### 题一：跳跳棋 (类似打家劫舍)

- **题意简述**：在一行 $N$ 个格子的棋盘上跳跃，**不允许跳到相邻格子**，求能获得的最高积分 。
- **输入格式**：第一行 $N$；第二行 $N$ 个格子的分数 $M$ 。
- **状态转移**：`dp[i] = max(dp[i-2] + M[i], dp[i-1])` 。

**【完整答案】**

Python

```python
N = int(input())
M = [0] + list(map(int, input().split()))
score = [0] * (N + 1)
score[1] = M[1]
for i in range(2, N + 1):
    # 选当前格子(则前一格不能选) vs 不选当前格子(保留前一格最大值)
    score[i] = max(score[i-2] + M[i], score[i-1])
print(score[N])
```

------

### 题二：最大子数组和 (Kadane 算法)

- **题意简述**：给定长度为 $n$ 的序列，选出其中**连续**且非空的一段，使得段内元素和最大 。
- **输入格式**：第一行 $n$；第二行 $n$ 个整数 。
- **状态转移**：`dp[i] = max(dp[i-1], 0) + a[i]` 。

**【完整答案】**



```python
n = int(input())
l = [0] + list(map(int, input().split()))
dp = [0] * (n + 1)
res = -float('inf')
for i in range(1, n + 1):
    # 如果前面的累加和小于0，则舍弃，从当前位置重新开始
    dp[i] = max(dp[i-1], 0) + l[i]
    res = max(res, dp[i])
print(res)
```

------

### 题三：跳格子一 (斐波那契跳跃)

- **题意简述**：总共 $n$ 个格子，每次只能跳跃**斐波那契数长度**（1, 2, 3, 5...），求恰好跳到第 $n$ 个格子的最高分 。
- **输入格式**：第一行 $n$；第二行 $n$ 个格子的分数 $a_i$ 。
- **核心逻辑**：需要预处理斐波那契数列作为可选的“步长” 。

**【完整答案 (优化版)】**

```python
import sys

input_data = sys.stdin.read().split()
n = int(input_data[0])
a = [0] + list(map(int, input_data[1:]))

# 1. 构造斐波那契步长
fibs = []
f1, f2 = 1, 2
while f1 <= n:
    fibs.append(f1)
    f1, f2 = f2, f1 + f2

# 2. DP 初始化
dp = [-float('inf')] * (n + 1)
dp[1] = a[1]

# 3. 状态转移
for i in range(2, n + 1):
    for f in fibs:
        prev = i - f
        if prev < 1: break # 步长过大，超出边界
        if dp[prev] != -float('inf'): # 确保起点可达
            new_score = dp[prev] + a[i]
            if new_score > dp[i]:
                dp[i] = new_score

print(dp[n])
```

