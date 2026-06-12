# Day 10 并查集

递归：所有节点的父节点到最后都是一个根节点，合并的时候把把一个节点的根节点值对齐另外一个。

```python
def find(x):
    if l[x] != x:
        l[x] = find(l[x])
    return l[x]

def merge(x, y):
    px = find(x)
    py = find(y)
    if px != py:
        l[px] = py 
```



### 1. 基础模板：合并与查询

**题目描述**：共有 $N$ 个元素和 $M$ 个操作。$Z=1$ 时合并 $X, Y$ 所在集合；$Z=2$ 时查询 $X, Y$ 是否在同一集合。

第一行包含两个整数 N,M(1≤N≤104,1≤M≤2×105)*N*,*M*(1≤*N*≤104,1≤*M*≤2×105) ,表示共有 N*N* 个元素和 M*M* 个操作。

接下来 M*M* 行，每行包含三个整数 Zi,Xi,Yi(1≤Zi≤2,1≤Xi,Yi≤N)*Z**i*,*X**i*,*Y**i*(1≤*Z**i*≤2,1≤*X**i*,*Y**i*≤*N*) 。

当 Zi=1*Z**i*=1 时，将 Xi*X**i* 与 Yi*Y**i* 所在的集合合并。

当 Zi=2*Z**i*=2 时，输出 Xi*X**i* 与 Yi*Y**i* 是否在同一集合内，是的输出 `Y` ；否则输出 `N` 。

## 输出描述

对于每一个 Zi=2*Z**i*=2 的操作，都有一行输出，每行包含一个大写字母，为 `Y` 或者 `N` 。

## 样例

**输入**

```text
4 7
2 1 2
1 1 2
2 1 2
1 3 4
2 1 4
1 2 3
2 1 4
```

**输出**

```text
N
Y
N
Y
```

```Python
N, M = map(int, input().split())
l = [0] * (N + 1)
for i in range(1, N + 1):
    l[i] = i 

def find(x):
    if l[x] != x:
        l[x] = find(l[x])
    return l[x]

def merge(x, y):
    px = find(x)
    py = find(y)
    if px != py:
        l[px] = py 

for _ in range(M):
    z, x, y = map(int, input().split())
    if z == 1:
        merge(x, y)
    else:
        if find(x) == find(y):
            print("Y")
        else:
            print("N")
```

------

### 2. 离散化哈希版：大数值编号

**题目描述**：元素编号范围达到 $10^9$，但操作数 $M$ 较小。要求完成合并与查询操作。

```python
N, M = map(int, input().split())
p = {}

def find(x):
    if x not in p:
        p[x] = x
    if p[x] != x:
        p[x] = find(p[x])
    return p[x]

def merge(x, y):
    px = find(x)
    py = find(y)
    if px != py:
        p[px] = py

for _ in range(M):
    z, x, y = map(int, input().split())
    if z == 1:
        merge(x, y)
    else:
        if find(x) == find(y):
            print("Y")
        else:
            print("N")
```

------

### 3. 应用题：连通块个数

**题目描述**：给你一个图，包含 $n$ 个点和 $m$ 条边，问最后有多少个连通块（即有多少个独立的圈子）。

```python
n = int(input())
m = int(input())
p = [0] * (n + 1)
for i in range(n):
    p[i] = i

def find(x):
    if p[x] != x:
        p[x] = find(p[x])
    return p[x]

def merge(x, y):
    px, py = find(x), find(y)
    if px != py:
        p[px] = py

for _ in range(m):
    a, b = map(int, input().split())
    merge(a, b)

cnt = 0
for i in range(n):
    if find(i) == i:
        cnt += 1

print(cnt)
```



