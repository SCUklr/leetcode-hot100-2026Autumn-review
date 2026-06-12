# Day 16 单源BFS

**最短路问题**

BFS，全称为广度优先搜索，与深度优先搜索DFS使用递归的方式来实现不同，BFS一般采用迭代法即可实现，一般需要借助“队列”这种数据结构来实现BFS。

DFS，打个形象的比方，就好比“不撞南墙不回头”，必须要走到“无路可走”才会回头（**回溯**），然后继续搜索下一条路径，直到再次“无路可走”。

而广度优先搜索BFS则有着完全不同的策略。BFS更像是“**层层推进**”，即先访问起始节点，然后访问其所有邻居节点，再依次访问这些邻居节点的邻居节点。通过这种**逐层扩展的方式**，BFS能够确保在访问某一层的所有节点之前不会深入到下一层。因此，BFS能够保证找到的路径是最短的（只有在无权图中可以保证最短，如果是在有权图中，需要使用Dijkstra算法来保证最短）。

## 广度优先搜索

```python
from collections import deque

def bfs(graph, start):
    queue = deque([start])
    visited = set([start])

    while queue:
        node = queue.popleft()
        print(f"visited node: {node}")

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)

# 示例图的表示
graph = {
    0: [1, 2],
    1: [0, 2, 3],
    2: [0, 1, 3, 4],
    3: [1, 2, 4],
    4: [2, 3]
}

bfs(graph, 0)  # 从节点 0 开始 BFS
```

------

# 离开中山路

**展示标签** MIDDLE

**时间限制**：1000ms **空间限制**：256M

### 题目描述

薯条哥买完东西后，打算坐车离开中山路。现在薯条哥在 $x_1, y_1$ 处，车站在 $x_2, y_2$ 处。现在给出一个 $n \times n (n \leq 1000)$ 的地图，$0$ 表示马路，$1$ 表示店铺（不能从店铺穿过），薯条哥只能垂直或水平着在马路上行进。薯条哥为了节省时间，他要求最短到达目的地距离（每两个相邻坐标间距离为 $1$）。你能帮他解决吗？

### 输入描述

- 第 $1$ 行包含一个数 $n (1 \leq n \leq 1000)$。
- 第 $2$ 行到第 $n+1$ 行：整个地图描述（$0$ 表示马路，$1$ 表示店铺，注意两个数之间没有空格）。
- 第 $n+2$ 行：四个数 $x_1, y_1, x_2, y_2 (1 \leq x_1, x_2, y_1, y_2 \leq n)$。

### 输出描述

输出一个数字，表示最短到达目的地距离。如果无法到达目的地，输出-1。例如，如果车站就建在店铺处，则一定无解。

### 样例

**输入**

```text
3
001
101
100
1 1 3 3
```

**输出**

```text
4
```

### 题解代码

```python
from collections import deque

def solve():
    n = int(input())
    # 构建地图，添加哨兵位或调整索引
    g = [''] 
    for _ in range(n):
        g.append('0' + input().strip()) 
    
    x1, y1, x2, y2 = map(int, input().split())
    
    # 方向数组：上下左右
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]
    
    # 距离数组，初始化为-1表示未访问
    dist = [[-1] * (n + 1) for _ in range(n + 1)]
    dist[x1][y1] = 0
    
    queue = deque()
    queue.append((x1, y1))
    
    while queue:
        x, y = queue.popleft()
        
        # 尝试四个方向
        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]
            
            # 边界检查和障碍检查
            if nx < 1 or nx > n or ny < 1 or ny > n:
                continue
            if g[nx][ny] == '1': 
                continue
            if dist[nx][ny] != -1: 
                continue
            
            dist[nx][ny] = dist[x][y] + 1
            queue.append((nx, ny))
    
    print(dist[x2][y2])

solve()
```

------

# 马的遍历

**展示标签** MIDDLE

**时间限制**：1000ms **空间限制**：256M

### 题目描述

有一个 $n \times m$ 的棋盘，在某个点 $(x, y)$ 上有一个马，要求你计算出马到达棋盘上任意一个点最少要走几步。

### 输入描述

输入只有一行四个整数，分别为 $n, m, x, y (1 \leq x \leq n \leq 400, 1 \leq y \leq m \leq 400)$。

### 输出描述

一个 $n \times m$ 的矩阵，代表马到达某个点最少要走几步（不能到达则输出 $-1$）。

### 样例

**输入**

```text
3 3 1 1
```

**输出**

```text
0    3    2    
3    -1   1    
2    1    4
```

### 题解代码

```python
from collections import deque

def solve():
    n, m, x, y = map(int, input().split())
    
    # 马走日：8个方向
    dx = [-2, -2, -1, -1, 1, 1, 2, 2]
    dy = [-1, 1, -2, 2, -2, 2, -1, 1]
    
    # 距离数组
    dist = [[-1] * (m + 1) for _ in range(n + 1)]
    dist[x][y] = 0
    
    queue = deque()
    queue.append((x, y))
    
    while queue:
        cx, cy = queue.popleft()
        
        for i in range(8):
            nx, ny = cx + dx[i], cy + dy[i]
            
            # 边界检查
            if nx < 1 or nx > n or ny < 1 or ny > m:
                continue
            # 访问检查
            if dist[nx][ny] != -1:
                continue
                
            dist[nx][ny] = dist[cx][cy] + 1
            queue.append((nx, ny))
    
    # 输出结果
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            print(dist[i][j], end=' ')
        print()

solve()
```

------

# 可达的节点数

**展示标签** MIDDLE

**时间限制**：1000ms **空间限制**：256M

### 题目描述

给定一个有向图，一共有 $n$ 个节点以及 $n$ 条边，问：从1号节点出发，$k$ 步之内能够到达哪些节点？

### 输入描述

- 第一行两个整数 $n, k (1 \leq n \leq 10^5, 1 \leq k \leq 10^{18})$，表示节点的数量，以及最多走的步数。
- 第二行 $n$ 个整数 $a_i (1 \leq a_i \leq n)$，表示从 $i$ 到 $a_i$ 有一条有向边。

### 输出描述

能到达的节点的编号，按从小到大的顺序输出。

### 样例

**输入**

```text
5 100
5 4 5 2 3
```

**输出**

```text
1 3 5
```

### 题解思路与代码

> **核心洞察**：这是一个“基环树”结构。每个点出度为1，意味着路径必定是“一条链 + 一个环”。 由于 $k$ 极大（$10^{18}$），我们不需要真的走 $k$ 步。一旦路径进入循环，就可以停止搜索，因为环内所有点最终都能到达。

```python
from collections import deque

def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split())) # a[i-1] 表示从节点 i 能到哪里
    
    # 用于记录从节点1出发能走到的所有节点
    reachable = set()
    # 模拟行走路径，用于检测环
    path = []
    visited = set() # 用于快速判断是否重复
    
    # 从节点1开始走 (注意节点编号从1开始)
    cur = 1
    steps = 0
    
    while steps <= k: 
        # 如果已经走过这个点，说明进入环了，剩下的步数随便走
        if cur in visited:
            # 此时，path 中记录的所有点都是可达的
            reachable.update(path)
            break
            
        visited.add(cur)
        path.append(cur)
        reachable.add(cur)
        
        # 如果走完了k步，也结束
        if steps == k:
            break
            
        # 走到下一个点
        cur = a[cur - 1] # cur是节点号，a索引是0-based
        steps += 1
    else:
        # 如果是因为steps > k退出循环（理论上不会，因为有if判断）
        pass
    
    # 输出结果，排序
    result = sorted(list(reachable))
    for node in result:
        print(node, end=' ')

solve()
```