# Day 20 图论 - 单源最短路（Dijkstra）

## 一、前置知识与核心原理

### 1. 适用场景
- 边权 **非负**（≥0）
- 求 **单源** 最短路径（从一个固定起点到所有点，或到某个终点）
- 常见变体：有向图 / 无向图 / 可能有重边 / 可能有自环
- **不适用**：负权边（需要 Bellman-Ford 或 SPFA）

### 2. 核心思想（贪心 + 优先队列）
每次选择当前「已知距离最小的未确定节点」，用它去更新邻居。

### 3. 两种主流写法对比（笔试最常用的是第一种）

| 写法风格                      | 是否使用 visited        | 重复入队 | 代码长度 | 笔试推荐度 | 说明                         |
| ----------------------------- | ----------------------- | -------- | -------- | ---------- | ---------------------------- |
| 松弛后直接入队 + 弹出时判过时 | 不使用                  | 允许     | 短       | ★★★★★      | 最稳、最常用、易写对         |
| 使用 visited 标记             | 使用                    | 允许     | 稍长     | ★★★★☆      | 部分公司喜欢，需注意标记时机 |
| 严格版（类似 Prim）           | 使用 + 只在未访问时松弛 | 较少     | 中       | ★★★☆☆      | 容易写错，不推荐初学者用     |

**笔试首选写法（懒惰删除版）** —— 记住这个模板就够了

```python
import heapq

# 建图（有向 / 无向 根据题目）
g = [[] for _ in range(n+1)]
# ... 加边 ...

dist = [float('inf')] * (n+1)
dist[start] = 0

pq = []
heapq.heappush(pq, (0, start))          # (距离, 节点)

while pq:
    d, u = heapq.heappop(pq)
    if d > dist[u]:                     # 过时就跳过
        continue
    for v, w in g[u]:
        if dist[v] > dist[u] + w:
            dist[v] = dist[u] + w
            heapq.heappush(pq, (dist[v], v))

# 答案：dist[target]   若 inf 则 -1
```



### 4. 常见错误一览表

| 错误写法                        | 后果                 | 正确写法                          |
| ------------------------------- | -------------------- | --------------------------------- |
| `float('int')`                  | ValueError           | `float('inf')`                    |
| `heapq.heappush(0, 1)`          | TypeError            | `heapq.heappush(pq, (0, 1))`      |
| `pq = ((0,1))`                  | 不是 list            | `pq = [(0,1)]` 或先创建空列表push |
| 忘记 `if d > dist[u]: continue` | 队列爆炸 / TLE / MLE | 必须加上                          |
| 无向图只加单向边                | 答案错               | 双向加边                          |
| `graph[u]` 而不是 `g[u]`        | NameError            | 统一变量名                        |

---

## 二、典型例题 1 —— 单源最短路（二）

https://www.neituiya.com/oj/3/975

## 题目描述

给定一个n*n*个点m*m*条边的有向图，图中可能存在重边和自环，所有边权均为正值。

请你求出11号点到n*n*号点的最短距离，如果无法从11号点走到n*n*号点，则输出−1−1。

## 输入描述

第一行包含整数n,m(1≤n,m≤105)*n*,*m*(1≤*n*,*m*≤105)。

接下来m*m*行每行包含三个整数x,y,z(1≤x,y≤n,1≤z≤104)*x*,*y*,*z*(1≤*x*,*y*≤*n*,1≤*z*≤104)，表示存在一条从点x*x*到点y*y*的有向边，边长为z*z*。

## 输出描述

输出一个整数，表示11号点到n*n*号点的最短距离。

如果路径不存在，则输出−1−1。

## 样例

**输入**

```text
3 3
1 2 2
2 3 1
1 3 4
```

**输出**

```text
3
```

**题目类型**：经典 Dijkstra  
**关键点**：有向图、正权、重边自环可能存在、输出 -1

**样例**
```
3 3
1 2 2
2 3 1
1 3 4
```
输出：`3` （1→2→3）

**标准代码（推荐背诵）**

```python
import heapq

n, m = map(int, input().split())
g = [[] for _ in range(n + 1)]

for _ in range(m):
    x, y, z = map(int, input().split())
    g[x].append((y, z))

dist = [float('inf')] * (n + 1)
dist[1] = 0

pq = []
heapq.heappush(pq, (0, 1))

while pq:
    d, u = heapq.heappop(pq)
    if d > dist[u]:
        continue
    for v, w in g[u]:
        if dist[v] > dist[u] + w:
            dist[v] = dist[u] + w
            heapq.heappush(pq, (dist[v], v))

ans = dist[n]
print(-1 if ans == float('inf') else ans)
```

---

## 三、典型例题 2 —— 【饿了么】闯关游戏(二)

【饿了么】2023-8-17-第三题-闯关游戏(二)[笔试使用指南](https://www.neituiya.com/detail/647198832882622464)

展示标签

HARD

时间限制：1000ms

空间限制：256M

## 题目描述

薯条哥参加了一个闯关游戏，游戏地图是一个迷宫，一共有 n*n* 个地点，并且这 n*n* 个地点通过 m*m* 条路进行联通。

由于游戏规则要求，薯条哥每次要从起点( 11 号节点)取一面旗帜，并放到官方要求的地点，然后返回起点，直到将所有旗送完。

薯条哥一共要送 q*q* 次旗，他想知道，他需要走的最短路程是多少？

## 输入描述

第一行输入三个整数 n,m,q(1≤n,m,q≤105)*n*,*m*,*q*(1≤*n*,*m*,*q*≤105) ，分别表示地点数、路径数和需要送达旗帜的地点数。

接下来 m*m* 行，每行输入三个整数 u,v(1≤u,v≤n,u≠v),w(1≤w≤104)*u*,*v*(1≤*u*,*v*≤*n*,*u*=*v*),*w*(1≤*w*≤104) ，表示地点 u*u* 和地点 v*v* 之间有一条长度为 w*w* 的道路。

最后一行输入 q*q* 个整数，表示需要送达旗帜的 q*q* 个地点。

## 输出描述

输出一个整数表示答案

## 样例1

**输入**

```text
4 3 3
1 2 1
2 3 2
3 4 3
2 3 4
```

**输出**

```text
20
```

**样例解释**

从11号点到22号点再回来，路程距离为22。

再从11号点到33号点再回来，路程距离为66。

最后从11号点到44号点再回来，路程距离为1212。

**题目类型**：Dijkstra + 简单变形  
**关键点**：

- 无向图（双向加边）
- 每次必须 **去 + 回** 起点
- 总距离 = ∑ (起点到 ti 的最短路 × 2)
- 只需跑一次 Dijkstra

**样例**
```
4 3 3
1 2 1
2 3 2
3 4 3
2 3 4
```
输出：`20` （2+6+12）

**标准代码**

```python
import heapq
import sys

n, m, q = map(int, input().split())

# 无向图，双向加边
g = [[] for _ in range(n + 1)]
for _ in range(m):
    u, v, w = map(int, input().split())
    g[u].append((v, w))
    g[v].append((u, w))

# Dijkstra 从 1 出发
dist = [float('inf')] * (n + 1)
dist[1] = 0

pq = []
heapq.heappush(pq, (0, 1))

while pq:
    d, u = heapq.heappop(pq)
    if d > dist[u]:
        continue
    for v, w in g[u]:
        if dist[v] > dist[u] + w:
            dist[v] = dist[u] + w
            heapq.heappush(pq, (dist[v], v))

# 读取 q 个目标点
targets = list(map(int, input().split()))

ans = 0
for t in targets:
    if dist[t] == float('inf'):
        print(-1)
        sys.exit(0)
    ans += dist[t] * 2

print(ans)
```

---

## 四、总结

1. 正权单源 → Dijkstra
2. 起点固定 → 建图后 dist[start]=0，pq 放 (0, start)
3. **核心三行**：
   - `if d > dist[u]: continue`
   - `if dist[v] > dist[u] + w`
   - `heappush (新距离, v)`
4. 无向图 → 双向加边
5. 答案 inf → 输出 -1
6. 来回路径 → dist × 2 累加


