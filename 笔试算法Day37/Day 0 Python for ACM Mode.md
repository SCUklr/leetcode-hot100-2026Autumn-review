# Python for ACM Mode



### 1. ACM 模式 vs LeetCode 的核心区别（Python 选手必看）

- **LeetCode**：只写函数核心逻辑，输入是参数，输出是 return。
- **ACM 模式**：要写**完整可执行程序**
  - 自己读输入（`input()`）
  - 自己处理所有数据
  - 自己 `print()` 输出结果
  - **没有主函数封装**，直接全局写代码就行
  - 常有多组测试数据、直到 EOF、特殊分隔符等

**Python 在 ACM 模式下最大的优势**：输入处理超级简单，几乎所有复杂输入都能几行搞定（其他语言要写很多代码）。

### 2. Python ACM 模式常用输入模板（强烈建议记熟）

```python
# 1. 单组数据，第一行 n，第二行 n 个整数
n = int(input())
a = list(map(int, input().split()))

# 2. 单组数据，一行直接多个整数（没有 n）
a = list(map(int, input().split()))

# 3. 多组数据，第一行 T，然后 T 组每组一行两个整数
T = int(input())
for _ in range(T):
    a, b = map(int, input().split())
    print(a + b)

# 4. 多组数据，直到 EOF（文件末尾）
import sys
for line in sys.stdin:
    a, b = map(int, line.split())
    print(a + b)

# 5. 读取不定行数，直到空行或 EOF
matrix = []
while True:
    try:
        line = input().strip()
        if not line:
            break
        row = list(map(int, line.split()))
        matrix.append(row)
    except EOFError:
        break
```

### 3. 保留的所有 Python 代码（已整理、修正小错误、加注释）

#### A+B（一）&（二）&（四）
```python
# 两行输入，每个整数一行（Python int 随便大）
a = int(input())
b = int(input())
print(a + b)
```

#### A+B（三） 多组数据
```python
T = int(input())
for _ in range(T):
    a, b = map(int, input().split())
    print(a + b)
```

#### 数组求和（一）
```python
n = int(input())
a = list(map(int, input().split()))
print(sum(a))
```

#### 数组求和（二） 没有 n，直接一行数字
```python
a = list(map(int, input().split()))
print(sum(a))
```

#### 数组求和（三） 多组 + 逗号分隔
```python
T = int(input())
for _ in range(T):
    a = list(map(int, input().split(',')))
    print(sum(a))
```

#### 矩阵求和（一）
```python
n, m = map(int, input().split())
matrix = []
for _ in range(n):
    matrix.append(list(map(int, input().split())))

res = 0
for i in range(n-1):
    for j in range(m-1):
        if matrix[i][j] + matrix[i][j+1] + matrix[i+1][j] + matrix[i+1][j+1] > n*m:
            res += 1
print(res)
```

#### 矩阵求和（二） 不定行数，每行格式 [1,2,3,...]
```python
def read_input():
    v = []
    try:
        while True:
            line = input().strip()
            if line:
                # 去掉首尾方括号，再按逗号分割
                row = list(map(int, line[1:-1].split(',')))
                v.append(row)
    except EOFError:
        pass
    return v

matrix = read_input()
n, m = len(matrix), len(matrix[0])
res = 0
for i in range(n-1):
    for j in range(m-1):
        if matrix[i][j] + matrix[i][j+1] + matrix[i+1][j] + matrix[i+1][j+1] > n*m:
            res += 1
print(res)
```

#### 字符串排序（一）
```python
n = int(input())
s = input().split()
cnts = {}
for x in s:
    cnts[x] = cnts.get(x, 0) + 1

# 按出现次数降序，次数相同按字典序升序
p = sorted(cnts.keys(), key=lambda x: (-cnts[x], x))
print(' '.join(p))
```

#### 字符串排序（二） 自定义排序规则
```python
from functools import cmp_to_key

s = input()  # rank 字符串
ranks = {char: i for i, char in enumerate(s)}

n = int(input())
res = [input() for _ in range(n)]

def cmp(a, b):
    m = min(len(a), len(b))
    for i in range(m):
        if a[i] != b[i]:
            return ranks[a[i]] - ranks[b[i]]
    return len(a) - len(b)

res.sort(key=cmp_to_key(cmp))
for t in res:
    print(t)
```

#### 最长路径系列（树上最长路径）

**（一）有向树，从父到子**
```python
from collections import defaultdict

g = defaultdict(list)
n = int(input())
for _ in range(n-1):
    a, b = map(int, input().split())
    g[a].append(b)

res = 0
def dfs(u, depth):
    global res
    res = max(res, depth)
    for v in g[u]:
        dfs(v, depth + 1)

dfs(1, 0)
print(res)
```

**（二）无向树**
```python
from collections import defaultdict

g = defaultdict(list)
n = int(input())
for _ in range(n-1):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)

res = 0
def dfs(u, fa, depth):
    global res
    res = max(res, depth)
    for v in g[u]:
        if v != fa:
            dfs(v, u, depth + 1)

dfs(1, -1, 0)   # 父节点用 -1 避免冲突
print(res)
```

**（四）输入是每个节点的父节点（一行）**
```python
from collections import defaultdict

g = defaultdict(list)
n = int(input())
parents = list(map(int, input().split()))  # parents[0] 是节点2的父节点

for i in range(2, n+1):
    p = parents[i-2]
    g[p].append(i)

res = 0
def dfs(u, depth):
    global res
    res = max(res, depth)
    for v in g[u]:
        dfs(v, depth + 1)

dfs(1, 0)
print(res)
```

**（五）带权有向边**
```python
n = int(input())
g = [[] for _ in range(n+1)]
for _ in range(n-1):
    a, b, c = map(int, input().split())
    g[a].append((b, c))

res = 0
def dfs(u, depth):
    global res
    res = max(res, depth)
    for v, w in g[u]:
        dfs(v, depth + w)

dfs(1, 0)
print(res)
```

### 4. Python 选手 ACM 模式生存指南（强烈推荐）

1. **输入几乎全靠这三板斧**：
   - `int(input())`
   - `list(map(int, input().split()))`
   - `list(map(int, input().split(',')))`

2. **多组数据必记**：
   ```python
   T = int(input())
   for _ in range(T):
       ...
   ```

3. **不定行数/直到 EOF**：
   用 `try-except EOFError` 或 `sys.stdin`

4. **Python int 永远不爆** → 大数问题直接秒杀（A+B 四）

5. **时间足够宽松**：n≤10⁵ 的题基本随便写，O(n²) 小心点就行

6. **常用内置神器**：
   - `sum(a)`
   - `sorted(..., key=lambda ...)`
   - `defaultdict(list)`
   - `collections.Counter`









# ACM模式Python题解整理

## 一、整数处理

### A+B（一）

python

```
# 读取两个整数
a = int(input())
b = int(input())

# 输出两个整数的和
print(a + b)
# 读取两个整数
a = int(input())
b = int(input())

# 输出两个整数的和
print(a + b)
```

### A+B（二）

python

```
# 读取两个整数
a = int(input())
b = int(input())

# 输出两个整数的和
print(a + b)
# 读取两个整数
a = int(input())
b = int(input())

# 输出两个整数的和
print(a + b)
```

### A+B（三）

python

```
# 读取测试用例的数量
T = int(input())

# 处理每个测试用例
for _ in range(T):
    # 一行读取两个整数
    a, b = map(int, input().split())
    
    # 输出两个数的和
    print(a + b)
# 读取测试用例的数量
T = int(input())

# 处理每个测试用例
for _ in range(T):
    # 一行读取两个整数
    a, b = map(int, input().split())
    
    # 输出两个数的和
    print(a + b)
```

### A+B（四）

python

```
# 读取两个整数
a = int(input())
b = int(input())

# 输出两个整数的和
print(a + b)
# 读取两个整数
a = int(input())
b = int(input())

# 输出两个整数的和
print(a + b)
```

## 二、一维数组处理

### 数组求和（一）

python

```
n = int(input())
a = list(map(int, input().split()))
print(sum(a))
n = int(input())
a = list(map(int, input().split()))
print(sum(a))
```

### 数组求和（二）

python

```
a = list(map(int, input().split()))
print(sum(a))
a = list(map(int, input().split()))
print(sum(a))
```

### 数组求和（三）

python

```
T = int(input())
for _ in range(T):
    a = list(map(int, input().split(',')))
    print(sum(a))
T = int(input())
for _ in range(T):
    a = list(map(int, input().split(',')))
    print(sum(a))
```

## 三、二维数组处理

### 矩阵求和（一）

python

```
n, m = map(int, input().split())
matrix = []
for i in range(n):
    matrix.append(list(map(int, input().split())))
    
res = 0  # 统计2*2的子矩阵中数值和大于n*m的个数
for i in range(n-1):
    for j in range(m-1):
        if matrix[i][j] + matrix[i+1][j] + matrix[i][j+1] + matrix[i+1][j+1] > n*m:
            res += 1
print(res)
n, m = map(int, input().split())
matrix = []
for i in range(n):
    matrix.append(list(map(int, input().split())))
    
res = 0  # 统计2*2的子矩阵中数值和大于n*m的个数
for i in range(n-1):
    for j in range(m-1):
        if matrix[i][j] + matrix[i+1][j] + matrix[i][j+1] + matrix[i+1][j+1] > n*m:
            res += 1
print(res)
```

### 矩阵求和（二）

python

```
def read_input():
    v = []
    try:
        while True:
            line = input().strip()
            if line:
                row = list(map(int, line[1:-1].split(',')))
                v.append(row)
            else:
                break
    except EOFError:
        pass
    return v

# 读取输入
v = read_input()
n, m = len(v), len(v[0])
res = 0 

# 遍历所有2*2的子矩阵
for i in range(n-1):
    for j in range(m-1):
        if v[i][j] + v[i+1][j] + v[i][j+1] + v[i+1][j+1] > n*m:
            res += 1

# 输出结果
print(res)
def read_input():
    v = []
    try:
        while True:
            line = input().strip()
            if line:
                row = list(map(int, line[1:-1].split(',')))
                v.append(row)
            else:
                break
    except EOFError:
        pass
    return v

# 读取输入
v = read_input()
n, m = len(v), len(v[0])
res = 0 

# 遍历所有2*2的子矩阵
for i in range(n-1):
    for j in range(m-1):
        if v[i][j] + v[i+1][j] + v[i][j+1] + v[i+1][j+1] > n*m:
            res += 1

# 输出结果
print(res)
```

## 四、字符串处理

### 字符串排序（一）

python

```
n = int(input())
cnts = {}  # 用于存储字符串及其出现次数
s = input().split()
for x in s:
    cnts[x] = cnts.get(x, 0) + 1  # 计算每个字符串出现的次数

# 将字符串按照出现次数降序排序，出现次数相同的按照字典序升序排序
p = sorted(cnts.keys(), key=lambda x: (-cnts[x], x))
for str in p:
    print(str, end=" ")
n = int(input())
cnts = {}  # 用于存储字符串及其出现次数
s = input().split()
for x in s:
    cnts[x] = cnts.get(x, 0) + 1  # 计算每个字符串出现的次数

# 将字符串按照出现次数降序排序，出现次数相同的按照字典序升序排序
p = sorted(cnts.keys(), key=lambda x: (-cnts[x], x))
for str in p:
    print(str, end=" ")
```

### 字符串排序（二）

python

```
from functools import cmp_to_key

ranks = {}
s = input()

# 根据每个字符在字符串中的位置赋不同的权值
for i, char in enumerate(s):
    ranks[char] = i

n = int(input())
res = []
for _ in range(n):
    res.append(input())

# 定义比较函数
def cmp(a, b):
    m = min(len(a), len(b))
    for i in range(m):
        # 根据 rank 值比较
        if a[i] != b[i]:
            return ranks[a[i]] - ranks[b[i]]
    # 前 m 个字符都相同，则谁的字符串长度小，对应的字典序小
    return len(a) - len(b)

# 按照指定的规则进行排序
res.sort(key=cmp_to_key(cmp))

# 输出排序后的结果
for t in res:
    print(t)
from functools import cmp_to_key

ranks = {}
s = input()

# 根据每个字符在字符串中的位置赋不同的权值
for i, char in enumerate(s):
    ranks[char] = i

n = int(input())
res = []
for _ in range(n):
    res.append(input())

# 定义比较函数
def cmp(a, b):
    m = min(len(a), len(b))
    for i in range(m):
        # 根据 rank 值比较
        if a[i] != b[i]:
            return ranks[a[i]] - ranks[b[i]]
    # 前 m 个字符都相同，则谁的字符串长度小，对应的字典序小
    return len(a) - len(b)

# 按照指定的规则进行排序
res.sort(key=cmp_to_key(cmp))

# 输出排序后的结果
for t in res:
    print(t)
```

## 五、图论输入处理

### 最长路径（一）

python

```
from collections import defaultdict

g = defaultdict(list)  # 邻接表建图
n = int(input())  # n为节点个数
res = 0  # res为最长路径

# 深度优先搜索
def dfs(u, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        dfs(x, depth + 1)

# 读取输入并建图
for _ in range(1, n):
    a, b = map(int, input().split())
    g[a].append(b)  # a-->b的有向边

dfs(1, 0)
print(res)
from collections import defaultdict

g = defaultdict(list)  # 邻接表建图
n = int(input())  # n为节点个数
res = 0  # res为最长路径

# 深度优先搜索
def dfs(u, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        dfs(x, depth + 1)

# 读取输入并建图
for _ in range(1, n):
    a, b = map(int, input().split())
    g[a].append(b)  # a-->b的有向边

dfs(1, 0)
print(res)
```

### 最长路径（二）

python

```
from collections import defaultdict

g = defaultdict(list)  # 邻接表建图
n, res = 0, 0  # n为节点个数，res为最长路径

def dfs(u, fa, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        # 跳过父节点，避免搜索已经走过的路径
        if x == fa:
            continue
        dfs(x, u, depth + 1)

n = int(input())
for _ in range(1, n):
    a, b = map(int, input().split())
    g[a].append(b)  # a-->b的有向边
    g[b].append(a)  # b-->a的有向边

dfs(1, 0, 0)
print(res)
from collections import defaultdict

g = defaultdict(list)  # 邻接表建图
n, res = 0, 0  # n为节点个数，res为最长路径

def dfs(u, fa, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        # 跳过父节点，避免搜索已经走过的路径
        if x == fa:
            continue
        dfs(x, u, depth + 1)

n = int(input())
for _ in range(1, n):
    a, b = map(int, input().split())
    g[a].append(b)  # a-->b的有向边
    g[b].append(a)  # b-->a的有向边

dfs(1, 0, 0)
print(res)
```

### 最长路径（三）

python

```
from collections import defaultdict

n, res = 0, 0  # n为节点个数，res为最长路径
g = defaultdict(list)  # 离散化邻接表建图

# 深度优先搜索
def dfs(u, fa, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        # 跳过父节点，避免搜索已经走过的路径
        if x == fa:
            continue
        dfs(x, u, depth + 1)

n = int(input())
for _ in range(1, n):
    a, b = map(int, input().split())
    g[a].append(b)  # a-->b的有向边
    g[b].append(a)  # b-->a的有向边

dfs(1, 10**9 + 1, 0)
print(res)
from collections import defaultdict

n, res = 0, 0  # n为节点个数，res为最长路径
g = defaultdict(list)  # 离散化邻接表建图

# 深度优先搜索
def dfs(u, fa, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        # 跳过父节点，避免搜索已经走过的路径
        if x == fa:
            continue
        dfs(x, u, depth + 1)

n = int(input())
for _ in range(1, n):
    a, b = map(int, input().split())
    g[a].append(b)  # a-->b的有向边
    g[b].append(a)  # b-->a的有向边

dfs(1, 10**9 + 1, 0)
print(res)
```

### 最长路径（四）

python

```
from collections import defaultdict

n, res = 0, 0  # n为节点个数，res为最长路径
g = defaultdict(list)  # 领接表建图

# 深度优先搜索
def dfs(u, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        dfs(x, depth + 1)

n = int(input())
w = list(map(int, input().split()))
for i in range(2, n + 1):
    g[w[i-2]].append(i)  # x-->i的有向边

dfs(1, 0)
print(res)
from collections import defaultdict

n, res = 0, 0  # n为节点个数，res为最长路径
g = defaultdict(list)  # 领接表建图

# 深度优先搜索
def dfs(u, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        dfs(x, depth + 1)

n = int(input())
w = list(map(int, input().split()))
for i in range(2, n + 1):
    g[w[i-2]].append(i)  # x-->i的有向边

dfs(1, 0)
print(res)
```

### 最长路径（五）

python

```
n = int(input())
g = [[] for _ in range(n + 1)]  # 领接表建图
res = 0  # n为节点个数，res为最长路径

# 读取输入并构建图
for _ in range(n - 1):
    a, b, c = map(int, input().split())
    g[a].append((b, c))  # a-->b的有向边

def dfs(u, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        dfs(x[0], depth + x[1])

dfs(1, 0)
print(res)
n = int(input())
g = [[] for _ in range(n + 1)]  # 领接表建图
res = 0  # n为节点个数，res为最长路径

# 读取输入并构建图
for _ in range(n - 1):
    a, b, c = map(int, input().split())
    g[a].append((b, c))  # a-->b的有向边

def dfs(u, depth):
    global res
    res = max(res, depth)  # 更新最大路径
    for x in g[u]:
        dfs(x[0], depth + x[1])

dfs(1, 0)
print(res)
```

## ACM模式Python要点总结：

1. 输入处理：
   - 单行整数：`int(input())`
   - 一行多个整数：`map(int, input().split())`
   - 多行输入：使用循环配合`input()`
   - 自定义分隔符：`input().split(',')`
2. 数组/矩阵处理：
   - 一维数组：`list(map(int, input().split()))`
   - 二维矩阵：嵌套循环读取每行
3. 字符串处理：
   - 字符串分割：`input().split()`
   - 字典排序：使用`sorted()`配合`key`参数
4. 图论处理：
   - 邻接表：使用`defaultdict(list)`或列表
   - DFS遍历：递归实现，注意避免重复访问
5. 输出格式：
   - 默认换行：`print()`
   - 不换行：`print(x, end=" ")`
   - 格式化输出：`print(f"{result}")`



