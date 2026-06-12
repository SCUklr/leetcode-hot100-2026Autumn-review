# Day 23 线性 DP 之二维数组

2026.2.8

这三道题本质上都属于 **二维网格上的动态规划（Grid DP）**，核心共性是：
**状态由“位置”唯一决定，转移只来自有限、方向固定的前驱位置**，并且 **不存在回退（无环 DAG）**，因此可以按坐标顺序线性扫描。

------

## 一、这类题的共性抽象

### 1️⃣ 状态设计高度一致

几乎都可以抽象成：

- `f[i][j]`：到达格子 `(i, j)` 时的**最优值**
  - 可能是：路径数、最大收益、最大累计权值
- 起点状态显式给出（如 `(0,0)` 或 `(1,1)`）

### 2️⃣ 转移方向固定（DAG）

- 只能向 **右 / 下**
- 或只能向 **“更靠右的列”**（第三题的“不能回跳”本质）

👉 **不存在环**，所以：

- 不需要 visited
- 不需要 BFS / DFS
- 直接 DP 扫描

### 3️⃣ 转移本质是「从合法前驱取最优」

统一范式：

```text
f[i][j] = max / sum ( f[prev_i][prev_j] ) + 当前格子权值
```

不同题的区别只有三点：

- 前驱集合不同
- 是 max 还是 sum
- 是否有 forbidden（ban）点

------

## 二、通用代码骨架（二维 DP）

### ① 路径数类（计数）

```python
f[i][j] = f[i-1][j] + f[i][j-1]
```

常见附加条件：

- 障碍点 → `f[i][j]=0`
- 取模

------

### ② 最大收益 / 最大累计值

```python
f[i][j] = max(f[i-1][j], f[i][j-1]) + w[i][j]
```

常见技巧：

- `f` 初始化为 `-inf`
- 起点单独赋值
- 边界靠 `-inf` 自动规避

------

### ③ 只允许“向前”的跳跃（列单调）

```python
f[cur] = max( f[所有合法前驱] ) + w[cur]
```

只要**某个坐标维度单调递增**，就一定能 DP。

------

## 三、原题 + 原代码（完整保留）

------

## 题 1：马拦过河卒（路径计数 DP）

### 题目描述

棋盘上 A 点有一个过河卒，需要走到目标 B 点。卒可以向下或向右走。
棋盘上 C 点有一个对方的马，马所在点及其一步跳跃可达的点均为“控制点”，卒不能经过。

A 点 `(0,0)`，B 点 `(n,m)`，马坐标给定。

求卒从 A 到 B 的**路径条数**，结果对 `1e9+7` 取模。

------

### 原代码（路径计数 DP + 禁用点）

```python
import sys
n, m, hx, hy = map(int, sys.stdin.readline().split()) # 读取 B 点和马的坐标
mod = 10**9 + 7 # int 不要写1e9 + 7！
# 哪些点被 ban 了
ban = set() 
dx = [2, 1, -1, -2, -2, -1, 1, 2, 0]
dy = [1, 2, 2, 1, -1, -2, -2, -1, 0]

for k in range(9):
  x = hx + dx[k]
  y = hy + dy[k]
  ban.add((x, y))

# DP 存储 走到某一个具体格子 (i,j)，一共有多少种走法 本题只能向下或者向右移动
f = [[0] * (m + 1) for _ in range(n + 1)] # m 列 n 行
# 起点
if (0, 0) not in ban:
  f[0][0] = 1
for i in range(n + 1):
  for j in range(m + 1):
    if (i, j) in ban:
      f[i][j] = 0
      continue
    if i == 0 and j == 0: # 只能向右或者向下移动 如果还在原点就先移动出去
      continue
    ways = 0
    if i > 0:
      ways += f[i - 1][j] # 动态更新
    if j > 0:
      ways += f[i][j - 1]
    f[i][j] = ways % mod # 题目要求
# 输出
print(f[n][m])
```

------

## 题 2：采草莓（最少步数 + 最大收益 DP）

### 题目描述

机器人在 `n×m` 草莓矩阵中，从 `(0,0)` 出发，只能向右或向下。
每个格子有价值，要求累计价值 ≥ `g`，**问最少移动次数**。

------

### 原代码（最大收益 DP + 反推最小步数）

```python
N = 1010
n, m, k = map(int, input().split())
g = [[0] * N for _ in range(N)]
f = [[0] * N for _ in range(N)]
for i in range(1, n + 1):
    line = input().split()
    for j in range(1, m + 1):
        g[i][j] = int(line[j - 1])
res = 10**9
for i in range(1, n + 1):
    for j in range(1, m + 1):
        f[i][j] = max(f[i - 1][j], f[i][j - 1]) + g[i][j]
        if f[i][j] >= k:
            res = min(res, abs(i - 1) + abs(j - 1))

print(-1 if res == 10**9 else res)
```

**关键理解**：
所有权值为正 → 最大前缀和单调 → 第一次达到 `g` 的 `(i,j)` 一定是最优步数候选。

------

## 题 3：最大硬币数（限制跳跃 DP）

### 题目描述

`n×n` 棋盘，从 `(1,1)` 出发，跳跃规则类似“马”，但**只能向右推进，不能回跳**。
求能获得的最大硬币数。

------

### 原代码（列单调 DP）

```python
n = int(input())
w = [[0]*(n+1) for _ in range(n+1)]
f = [[-10**18]*(n+1) for _ in range(n+1)]  #状态方程初始化为负无穷
dx = [1, -1, 2, -2]
dy = [2, 2, 1, 1]

for i in range(1, n+1):
    w[i][1:]=list(map(int,input().split()))

f[1][1] = w[1][1]
for i in range(2, n+1):
    for j in range(1, n+1):
        for k in range(4):
            x = j - dx[k]
            y = i - dy[k]
            if x < 1 or x > n or y < 1 or y > n:
                continue
            f[j][i] = max(f[j][i], f[x][y] + w[j][i])

res = 0
for i in range(1, n+1):
    res = max(res, f[i][n])

print(res)
```

------

## 四、一句话总括

> **只要网格移动是单向、无回退的，几乎都可以建 `f[i][j]`，
> 路径数用加法，最优值用 max，障碍点直接清零或跳过。**

