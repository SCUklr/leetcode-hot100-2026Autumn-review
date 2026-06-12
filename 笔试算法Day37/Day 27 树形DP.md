# Day 27 树形DP

## 树形DP原理与模板

**树形DP** 是指在树结构上进行的动态规划，通常利用深度优先搜索（DFS）自底向上（或自顶向下）递推。由于树天然具有递归性质（子树结构），我们可以先处理子节点的信息，再根据子节点的信息来更新父节点的状态。

### 常见状态定义
- `dp[u][0]`：以 u 为根的子树中，u 处于某种状态（如白色/不选）时的最优值。
- `dp[u][1]`：以 u 为根的子树中，u 处于另一种状态（如红色/选）时的最优值。

### 基本模板（C++风格）
```cpp
void dfs(int u, int fa) {
    // 初始化当前节点的状态
    // 例如：dp[u][0] = 0; dp[u][1] = 1; 等
    for (int v : g[u]) {
        if (v == fa) continue;
        dfs(v, u);
        // 根据子节点 v 的信息更新 u 的状态
        // 例如：dp[u][0] += max(dp[v][0], dp[v][1]);
        //        dp[u][1] += dp[v][0];
    }
    // 可选：更新全局答案（如直径）
}
```
调用 `dfs(root, 0)` 即可。

---

## 题目一：红白染色树

**在线测评链接**：[https://www.neituiya.com/oj/3/90](https://www.neituiya.com/oj/3/90)  
**难度系数**：6

### 题目描述
有一棵 n 个节点的树，每个节点初始被染成红色（R）或白色（W）。每次操作可以选择一个节点改变其颜色（红变白，白变红）。问最少需要多少次操作，才能使得树上任意相邻两个节点的颜色不同。

### 输入描述
- 第一行一个正整数 n (1 ≤ n ≤ 10^5)
- 第二行一个长度为 n 的字符串，仅由 'R' 和 'W' 组成，第 i 个字符表示 i 号节点的初始颜色。
- 接下来 n-1 行，每行两个整数 u, v，表示 u 和 v 之间有一条边。

### 输出描述
一个整数，表示最少操作次数。

### 样例
**输入**
```
5
RRWWR
1 2
1 3
2 4
4 5
```
**输出**
```
2
```
**样例解释**：对 1 号和 3 号节点各操作一次即可。

### 解法思路（树形DP）
每个节点只有两种状态：白色（0）或红色（1）。  
定义 `f[i][0/1]` 表示以 i 为根的子树中，将 i 染成白色/红色时，该子树内所需的最少操作次数。

- **初始化**：  
  如果 i 本身为白色：`f[i][0] = 0, f[i][1] = 1`（需要一次操作变成红色）  
  如果 i 本身为红色：`f[i][0] = 1, f[i][1] = 0`

- **转移**：  
  若 i 染成白色，则所有子节点必须为红色：`f[i][0] += sum(f[son][1])`  
  若 i 染成红色，则所有子节点必须为白色：`f[i][1] += sum(f[son][0])`

最终答案为 `min(f[root][0], f[root][1])`。

#### Java代码
```java
import java.util.*;

public class Main {
    static final int N = (int)1e5 + 10;
    static int n;
    static int[] w = new int[N];
    static int[][] f = new int[N][2];
    static List<Integer>[] g = new ArrayList[N];
    static String s;

    static void dfs(int u, int fa) {
        f[u][w[u] ^ 1] = 1;
        for (int x : g[u]) {
            if (x == fa) continue;
            dfs(x, u);
            f[u][w[u]] += f[x][w[u] ^ 1];
            f[u][w[u] ^ 1] += f[x][w[u]];
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        n = sc.nextInt();
        s = sc.next();
        s = " " + s;
        for (int i = 1; i <= n; i++) {
            g[i] = new ArrayList<>();
            w[i] = (s.charAt(i) == 'R') ? 1 : 0;
        }
        for (int i = 1; i < n; i++) {
            int a = sc.nextInt(), b = sc.nextInt();
            g[a].add(b);
            g[b].add(a);
        }
        dfs(1, 0);
        System.out.println(Math.min(f[1][0], f[1][1]));
    }
}
```

#### Python代码
```python
import sys
sys.setrecursionlimit(10**6)
from collections import defaultdict

n = int(input())
s = input()
s = ' ' + s
g = defaultdict(list)
for _ in range(n - 1):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)

w = [0] * (n + 1)
for i in range(1, n + 1):
    w[i] = 1 if s[i] == 'R' else 0

f = [[0, 0] for _ in range(n + 1)]

def dfs(u, fa):
    f[u][not w[u]] = 1
    for x in g[u]:
        if x == fa: continue
        dfs(x, u)
        f[u][w[u]] += f[x][not w[u]]
        f[u][not w[u]] += f[x][w[u]]

dfs(1, 0)
print(min(f[1][0], f[1][1]))
```

---

## 题目二：树的直径

**在线测评链接**：[https://www.neituiya.com/oj/3/85](https://www.neituiya.com/oj/3/85)  
**难度系数**：6

### 题目描述
给定一棵树，每条边有一个权值（可能为负数）。树中两点之间的距离定义为连接两点的路径边权之和。树中最远的两个节点之间的距离称为树的直径。求树的直径（即最长链的距离）。

### 输入描述
- 第一行一个正整数 n (1 ≤ n ≤ 10^5)
- 接下来 n-1 行，每行三个整数 u, v, w，表示 u 和 v 之间有一条权值为 w 的边（-10^4 ≤ w ≤ 10^4）

### 输出描述
一个整数，表示树的最长链距离。

### 样例
**输入**
```
6
1 2 1
1 3 2
2 4 3
4 5 1
3 6 2
```
**输出**
```
9
```
**样例说明**：最长路径为 6→3→1→2→4→5，距离为 2+2+1+3+1 = 9。

### 解法思路（树形DP）
枚举路径的中间节点，记录以每个节点为根的子树中，从该节点出发的最长路径和次长路径，二者相加即为经过该节点的最长路径。  
定义 `f[u][0]` 为以 u 为根的子树中，从 u 到某个叶子节点的最长路径长度；`f[u][1]` 为次长路径长度。

- **初始化**：均为 0。
- **转移**：对于每个子节点 v，边权为 w，尝试用 `f[v][0] + w` 更新 `f[u][0]` 和 `f[u][1]`。
- 每处理完一个节点，用 `f[u][0] + f[u][1]` 更新全局答案 `res`。

#### Java代码
```java
import java.util.*;

class Node {
    int x, w;
    Node(int x, int w) { this.x = x; this.w = w; }
}

public class Main {
    static final int N = (int)1e5 + 10;
    static List<Node>[] g = new ArrayList[N];
    static int[][] f = new int[N][2];
    static int res = Integer.MIN_VALUE;

    static void dfs(int u, int fa) {
        for (Node son : g[u]) {
            int x = son.x, w = son.w;
            if (x == fa) continue;
            dfs(x, u);
            if (f[x][0] + w >= f[u][0]) {
                f[u][1] = f[u][0];
                f[u][0] = f[x][0] + w;
            } else if (f[x][0] + w > f[u][1]) {
                f[u][1] = f[x][0] + w;
            }
        }
        res = Math.max(res, f[u][0] + f[u][1]);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int i = 1; i <= n; i++) g[i] = new ArrayList<>();
        for (int i = 1; i < n; i++) {
            int a = sc.nextInt(), b = sc.nextInt(), c = sc.nextInt();
            g[a].add(new Node(b, c));
            g[b].add(new Node(a, c));
        }
        dfs(1, 0);
        System.out.println(res);
    }
}
```

#### Python代码
```python
import sys
sys.setrecursionlimit(10**7)
from collections import defaultdict

g = defaultdict(list)
f = [[0, 0] for _ in range(100010)]
res = -10**9

def dfs(u, fa):
    global res
    for x, w in g[u]:
        if x == fa: continue
        dfs(x, u)
        if f[x][0] + w >= f[u][0]:
            f[u][1] = f[u][0]
            f[u][0] = f[x][0] + w
        elif f[x][0] + w > f[u][1]:
            f[u][1] = f[x][0] + w
    res = max(res, f[u][0] + f[u][1])

n = int(input())
for _ in range(n - 1):
    a, b, c = map(int, input().split())
    g[a].append((b, c))
    g[b].append((a, c))
dfs(1, 0)
print(res)
```

---

## 题目三：最长路径（颜色交替）

**在线测评链接**：[https://www.neituiya.com/oj/3/84](https://www.neituiya.com/oj/3/84)  
**难度系数**：6

### 题目描述
给定一棵树，每条边被染成红色（R）或蓝色（B）。求一条最长的路径，使得路径上相邻的两条边颜色不同。路径长度定义为路径上的边数。

### 输入描述
- 第一行一个正整数 n (1 ≤ n ≤ 10^5)
- 接下来 n-1 行，每行两个整数 u, v 和一个字符 ch，表示 u 和 v 之间有一条边，颜色为 ch（'R' 或 'B'）

### 输出描述
一个整数，表示最长路径的长度。

### 样例
**输入**
```
4
1 2 R
2 3 B
3 4 B
```
**输出**
```
2
```
**样例解释**：路径 1-2-3 满足相邻边颜色不同（R→B），长度为 2。

### 解法思路（树形DP）
本题与树的直径类似，但路径需要满足相邻边颜色不同。  
定义 `f[u][0]` 表示以 u 为起点，且与 u 相连的边为红色的最长路径长度；`f[u][1]` 表示以 u 为起点，且与 u 相连的边为蓝色的最长路径长度。

- **初始化**：均为 0。
- **转移**：对于子节点 v，边权为 1，颜色为 c（0红/1蓝）：
  - 如果 c = 0（红），则 `f[u][0] = max(f[u][0], f[v][1] + 1)`
  - 如果 c = 1（蓝），则 `f[u][1] = max(f[u][1], f[v][0] + 1)`
- 经过节点 u 的最长路径可以由 `f[u][0] + f[u][1]` 得到，更新全局答案。

#### Java代码
```java
import java.util.*;

class Node {
    int node, color;
    Node(int node, int color) { this.node = node; this.color = color; }
}

public class Main {
    static final int N = (int)1e5 + 10;
    static List<Node>[] g = new ArrayList[N];
    static int[][] f = new int[N][2];
    static int res;

    static void dfs(int u, int fa) {
        for (Node x : g[u]) {
            int son = x.node, color = x.color;
            if (son == fa) continue;
            dfs(son, u);
            f[u][color] = Math.max(f[u][color], f[son][1 - color] + 1);
            res = Math.max(res, f[u][0] + f[u][1]);
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int i = 1; i <= n; i++) g[i] = new ArrayList<>();
        Map<Character, Integer> mp = new HashMap<>();
        mp.put('R', 0); mp.put('B', 1);
        for (int i = 1; i < n; i++) {
            int a = sc.nextInt(), b = sc.nextInt();
            char ch = sc.next().charAt(0);
            g[a].add(new Node(b, mp.get(ch)));
            g[b].add(new Node(a, mp.get(ch)));
        }
        dfs(1, 0);
        System.out.println(res);
    }
}
```

#### Python代码
```python
import sys
sys.setrecursionlimit(10**6)
class Node:
    def __init__(self, node, color):
        self.node = node
        self.color = color

N = 100010
g = [[] for _ in range(N)]
f = [[0, 0] for _ in range(N)]
res = 0

def dfs(u, fa):
    global res
    for x in g[u]:
        son, color = x.node, x.color
        if son == fa: continue
        dfs(son, u)
        f[u][color] = max(f[u][color], f[son][1 - color] + 1)
        res = max(res, f[u][0] + f[u][1])

n = int(input())
mp = {'R': 0, 'B': 1}
for _ in range(n - 1):
    a, b, ch = input().split()
    a, b = int(a), int(b)
    g[a].append(Node(b, mp[ch]))
    g[b].append(Node(a, mp[ch]))
dfs(1, 0)
print(res)
```