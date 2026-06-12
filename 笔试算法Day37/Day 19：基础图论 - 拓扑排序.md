# Day 19 基础图论 - 拓扑排序

## 一、 核心前置知识

**拓扑排序 (Topological Sort)** 是处理“依赖关系”问题的核心算法。

### 1. 核心概念：入度 (Indegree)

- **含义**：有多少条边指向这个点。
- **现实意义**：
  - **摄像头题**：入度表示**被多少个摄像头监视**。
  - **排名题**：入度表示**有多少个球队排在你前面**。
- **关键点**：当一个点的**入度为 0** 时，说明它“自由了”（没人监视它，或者没人排在它前面），可以进入队列处理。

### 2. 算法流程 (BFS思路)

1. **建图**：记录每个点指向谁 (`g`)，同时统计每个点的入度 (`d`)。两个数组 一个二维数组记载节点的子节点是谁（图） 一个记录每个节点的入度
2. **找起点**：把所有 **入度为 0** 的点扔进队列 `q`。
3. **连锁反应**：
   - 从 `q` 拿出一个点 `t`（消除它）。
   - 找到 `t` 指向的所有点 `x`。
   - 把 `x` 的入度减 1（`d[x] -= 1`）。
   - **检测**：如果 `x` 的入度减到了 0，说明 `x` 也自由了，加入队列 `q`。

------

## 二、 题目解析

### 题目 1：摄像头 (Camera)

#### 1. 题目描述

食品店里有 n 个摄像头，这种摄像头很笨拙，只能拍摄到固定位置。现有一群胆大妄为的松鼠想要抢劫食品店，为了不让摄像头拍下他们犯罪的证据，他们抢劫前的第一件事就是砸毁这些摄像头。

为了便于砸毁摄像头，松鼠歹徒们把所有摄像头和摄像头能监视到的地方统一编号，一个摄像头能被砸毁的条件是该摄像头所在位置不被其他摄像头监视。

现在你的任务是帮松鼠们计算是否可以砸掉所有摄像头，如不能则输出所有砸掉的摄像头的数量。

## 输入描述

第 11 行，两个整数 n,m(1≤n,m≤2×103)，表示摄像头的个数和m*m*个摄像头所能监控到的位置信息

第 22 到 m+1 行是摄像头的信息，包括：摄像头的位置 x，以及这个摄像头可以监视到的位置 y。(砸了在位置x的摄像头之后就监视不到位置y了)，其中，1≤x,y≤n

## 样例

**输入**

```text
5 3
1 2
2 3
3 1
```

**输出**

```text
2
```

**样例说明**

```
只能砸掉位置为4、5的摄像头。
```

#### 2. Python 代码解法

```python
from collections import deque

# 1. 读取 n 和 m
# n: 摄像头个数, m: 监控关系条数
n, m = map(int, input().split())

# 2. 初始化图和入度数组
# 使用 n + 1 即可，因为编号是从 1 到 n
g = [[] for _ in range(n + 1)] # 邻接表：g[a] 存储 a 监视了谁
d = [0] * (n + 1)              # 入度表：d[b] 记录 b 被多少个摄像头监视

# 3. 建图
for _ in range(m):
    a, b = map(int, input().split())
    g[a].append(b)  # a -> b 有向边：a 监视 b
    d[b] += 1       # b 被监视，入度 +1

# 4. 拓扑排序函数
def tpsort():
    q = deque()
    tplist = []  # 用于存储被成功砸掉的摄像头
    
    # 第一轮扫描：寻找一开始就没被任何摄像头监视的节点
    for i in range(1, n + 1):
        if d[i] == 0:
            q.append(i)
    
    # 核心循环：连锁砸除
    while q:
        t = q.popleft() 
        tplist.append(t)
        
        # 遍历 t 监视的所有位置 x
        for x in g[t]: 
            # 摄像头 t 被砸毁，它对 x 的监视消失，x 的入度减 1
            d[x] -= 1 
            # 如果 x 的入度减为 0，说明 x 现在不被任何剩余的摄像头监视，可以被砸掉
            if d[x] == 0:
                q.append(x)
                
    # 5. 输出结果
    # 如果砸掉的数量等于总数 n，说明可以全部砸掉
    if len(tplist) == n:
        print("YES")
    else:
        print(len(tplist))

# 执行算法
tpsort()
```

------

### 题目 2：郁闷的记者 (Depressed Reporter)

#### 1. 题目描述

**场景**：已知 $N$ 支球队和 $M$ 场比赛结果（A 赢 B 表示 A 排在 B 前面）。

**目标**：判断排名的结果。

- `No Results`：存在环（比如 A赢B，B赢C，C赢A），无法排名。
- `Many Sorted Results`：排名不唯一（存在多种可能性）。
- `Only One Sorted Results`：排名唯一。

#### 2. Python 代码解法

**核心逻辑点**：

如何判断 `Many Sorted Results`？

如果在拓扑排序的**任意时刻**，队列 `q` 中的元素个数大于 1，说明此时有多个球队都可以排在这个位置（谁先谁后都没问题），产生了分歧，因此排名不唯一。

```python
from collections import deque

# 1. 定义常量和数据结构
N = int(1e5) + 10
g = [[] for _ in range(N)] # 邻接表
d = [0] * N                # d[i]记录每个点的入度

# 2. 读取 n, m
try:
    line = input().split()
    if line:
        n, m = map(int, line)

        # 3. 建图
        for _ in range(m):
            a, b = map(int, input().split())
            g[a].append(b)  # 有向边 a -> b (a 赢了 b)
            d[b] += 1       # b 的入度 +1

        # 4. 拓扑排序函数
        def tpsort():
            q = deque()
            tplist = []  # 构成的拓扑序列
            flag = False # 标记：是否出现过多解的情况
            
            # 第一轮：把所有一场没输过的球队(入度0)入队
            for i in range(1, n+1):
                if d[i] == 0:  # 将所有入度为0的点入队
                    q.append(i)
            
            # 如果一开始就有多个球队入度为0，说明起点就不唯一
            if len(q) > 1:
                flag = True
                
            while q:
                # 在每一轮开始前，如果队列里有超过1个元素，说明当前这一步排名有分歧
                if len(q) > 1:
                    flag = True
                
                t = q.popleft()  # 将当前节点删除 并加入到拓扑序列中
                tplist.append(t)
                
                for x in g[t]:  # 遍历t的所有边，将其删除
                    d[x] -= 1  # 入度-1,相当于删除了这条边
                    if d[x] == 0:
                        q.append(x)
                
            # 5. 逻辑判断
            # 优先级 1: 如果没排满 n 个，说明有环，无解
            if len(tplist) < n:
                print("No Results")  # 没有拓扑序列
            # 优先级 2: 排满了，但是中间出现过分歧
            elif flag:
                print("Many Sorted Results")
            # 优先级 3: 完美
            else:
                print("Only One Sorted Results")

        # 执行算法
        tpsort()
except ValueError:
    pass
```