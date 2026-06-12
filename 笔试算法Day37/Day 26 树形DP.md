# Day 26 树形DP

2026.2.14 情人节快乐

请结合第三章的树形 DFS 专题再来刷本专题

## 算法讲解

树形 DP，顾名思义，其实就是在树的结构上所进行的动态规划，由于需要遍历整棵树，因此树形 DP 是基于 dfs 实现的。在 dfs 遍历节点维护信息的时候，采用类似 “后序遍历” 的思想：也就是说，对于每一个节点，需要利用其子节点来更新自身的信息，只有当所有儿子节点的信息都已经更新完毕之后，才能利用子节点的信息来更新当前节点的信息。树形 DP 的伪代码如下所示：

```
void dfs(int u,int fa) 
{
    对当前节点的信息进行初始化
    for(int &x:g[u]) //访问u的所有节点
    {
        if(x==fa)continue; 
        dfs(x,u);
        利用子节点的信息更新父节点
    }
}
```

动态规划的三要素：**状态方程定义、状态转移方程、状态初始化**。

- **状态方程定义**：根据题目的要求，我们定义 f[i] 为以 i 为根节点的子树的节点个数。

- **状态转移方程**：f[i]=(∑u∈if[u])+1，其中，u∈i 表示 u 是 i 的子节点。

  例如，题目的样例图，1 号节点子树的节点个数（5）=2 号节点子树的节点个数（3）+5 号节点子树的节点个数（1）+1

- **状态初始化**：我们可以初始化所有的 f[i]=1 (1≤i≤n)，这表示以 i 为根节点的子树的节点个数至少有 i 号节点这一个节点，这样初始化之后，上述的状态转移方程就变为：f[i]=∑u∈if[u]，其中，u∈i 表示 u 是 i 的子节点。

### 通用代码（子树节点个数示例）

#### Java

```java
import java.util.*;

public class Main {
    static final int N = (int)1e5 + 10;
    static ArrayList<Integer>[] g = new ArrayList[N];  // 邻接表的ArrayList写法，仅适用于点权建图
    static int[] f = new int[N];  // 以i为根节点的子树的节点数量

    static void dfs(int u, int fa) {  // 如果是有向图，就不需要fa这个变量
        f[u] = 1;  // 自身算作一个节点，状态方程的初始化
        for(int x : g[u]) {  // 访问u的所有节点
            if(x == fa) continue;  // 无向边才需要这一句，保证每个节点只会被访问一次
            dfs(x, u);  // 先遍历子节点，更新子节点信息，再由子节点来更新父节点信息
            f[u] += f[x];  // 根据状态方程，利用子节点信息更新父节点信息
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for(int i = 1; i <= n; i++) g[i] = new ArrayList<>();
        for(int i = 1; i < n; i++) {
            int a = sc.nextInt(), b = sc.nextInt();
            g[a].add(b);  // a->b建立一条边
            g[b].add(a);  // b->a建立一条边
        }
        dfs(1, 0);  // 从根节点开始，自顶向下搜索
        for(int i = 1; i <= n; i++) {
            System.out.print(f[i] + " ");
        }
    }
}
```

#### Python

```python
N = int(1e5) + 10
g = [[] for _ in range(N)]  # 邻接表的列表写法，仅适用于点权建图
f = [0 for _ in range(N)]  # 以i为根节点的子树的节点数量

def dfs(u, fa):  # 如果是有向图，就不需要fa这个变量
    f[u] = 1  # 自身算作一个节点，状态方程的初始化
    for x in g[u]:  # 访问u的所有节点
        if x == fa: continue  # 无向边才需要这一句，保证每个节点只会被访问一次
        dfs(x, u)  # 先遍历子节点，更新子节点信息，再由子节点来更新父节点信息
        f[u] += f[x]  # 根据状态方程，利用子节点信息更新父节点信息

n = int(input())
for i in range(1, n):
    a, b = map(int, input().split())
    g[a].append(b)  # a->b建立一条边
    g[b].append(a)  # b->a建立一条边
dfs(1, 0)  # 从根节点开始，自顶向下搜索
for i in range(1, n+1):
    print(f[i], end=' ')
```

通过这道题，我们会发现，树形 DP 的核心思想就是：**借助子节点的信息来更新父节点，做到在 \**O(n)\** 的时间复杂度枚举出所有的情况，从而求出最优解 / 方案数等**。

------

## 题目一：没有上司的舞会

在线测评链接：https://www.neituiya.com/oj/3/86

难度系数：5

### 题目描述

某大学有 n 个职员，编号为 1…n。

他们之间有从属关系，也就是说他们的关系就像一棵以校长为根的树，父结点就是子结点的直接上司。

现在有个周年庆宴会，宴会每邀请来一个职员都会增加一定的快乐指数 ri，但是呢，如果某个职员的直接上司来参加舞会了，那么这个职员就无论如何也不肯来参加舞会了。

所以，请你编程计算，邀请哪些职员可以使快乐指数最大，求最大的快乐指数。

### 输入描述

输入的第一行是一个整数 n(1≤n≤105)。

第 2 行是 n 个整数，第 i 个整数表示 i 号职员的快乐指数 ri(−105≤ri≤105)。

接下来 n−1 行，每行输入一对整数 l,k，代表 k 是 l 的直接上司。

### 输出描述

输出一行一个整数代表最大的快乐指数。

### 样例

输入：

```
7
1 1 1 1 1 1 1
1 3
2 3
6 4
7 4
4 5
3 5
```

输出：

```
5
```

### 题解（树形 DP 模板题）

我们按照动态规划的三要素来分析：

1. **状态方程定义**：定义 f[i][0/1] 表示第 i 个人没去 / 去的最大快乐指数。

2. **状态初始化**：

   - 若第 i 个人没去：f[i][0]=0
   - 若第 i 个人去了：f[i][1]=r[i]

   

3. **状态转移方程**：

   - 若 i 不参加舞会：f[i][0]=∑umax(f[u][0],f[u][1])（u 为 i 的下属）
   - 若 i 参加舞会：f[i][1]=(∑uf[u][0])+r[i]

   

最终答案为根节点（大 Boss）去或不去的最大值：max(f[root][0],f[root][1])。

### 代码

#### Java

```java
import java.util.*;

public class Main {
    static final int N = (int)1e5+10;
    static int n;
    static int[] d = new int[N], w = new int[N], f0 = new int[N], f1 = new int[N];
    static List<Integer>[] g = new ArrayList[N];
    
    // 深度优先搜索函数
    static void dfs(int u) {
        f1[u] = w[u];  // 选择当前节点
        for(int x : g[u]) {  // 遍历当前节点的所有子节点
            dfs(x);  // 对子节点进行深度优先搜索
            f0[u] += Math.max(f0[x], f1[x]);  // 如果当前节点未被选中，更新其权值
            f1[u] += f0[x];  // 如果当前节点被选中，更新其权值
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        n = sc.nextInt();  // 输入节点数量
        for(int i = 1; i <= n; i++) {
            w[i] = sc.nextInt();  // 输入每个节点的权值
            g[i] = new ArrayList<>();
        }
        int a, b;
        for(int i = 1; i < n; i++) {
            a = sc.nextInt();
            b = sc.nextInt();
            g[b].add(a);  // 构建有向图
            d[a]++;  // 记录每个节点的入度
        }
        int root = -1;
        for(int i = 1; i <= n; i++) {
            if(d[i] == 0) {  // 找到入度为0的节点，即根节点
                root = i;
                break;
            }
        }
        dfs(root);  // 从根节点开始深度优先搜索
        System.out.println(Math.max(f0[root], f1[root]));  // 输出最大权值
    }
}
```

#### Python

```python
# 没有上司的舞会
from collections import defaultdict

n = int(input())
w = [0] + list(map(int, input().split()))
d = [0] * (n + 1) # 入度

f = [[0] * 2 for _ in range(n + 1)] # 0不选当前节点 1选
g = defaultdict(list) # 用 dict 构建有向图 因为一个父节点 key 对应多个子节点 [value1, value2, ……]
    
for i in range(1, n):
    a, b = map(int, input().split())
    g[b].append(a) # 构建有向图， b 是 a 的父节点
    d[a] += 1 # 记录每个节点的入度

# k 是 l 的直接上司
# 深度优先搜索
# 要么不选 要么选你 计算你为跟的时候的权重最大值 然后递归
def dfs(u):
    f[u][1] = w[u] # 初始状态方程 选了你的时候你的值是多少
    for x in g[u]:
        dfs(x)
        f[u][0] += max(f[x][0], f[x][1]) # 如果当前节点未被选中，子节点必然选中
        f[u][1] += f[x][0] # 如果当前节点未被选中，更新其权值
  
# 找根节点  
root = -1
for i in range(1, n):
    if d[i] == 0: # 根节点
        root = i
        break
        
dfs(root)
print(max(f[root][0], f[root][1]))  # 输出最大权值 
```

------

## 题目二：最大子树和

在线测评链接：https://www.neituiya.com/oj/3/87

难度系数：5

### 题目描述

小明对数学饱有兴趣，并且是个勤奋好学的学生，总是在课后留在教室向老师请教一些问题。一天他早晨骑车去上课，路上见到一个老伯正在修剪花花草草，顿时想到了一个有关修剪花卉的问题。于是当日课后，小明就向老师提出了这个问题：

一株奇怪的花卉，上面共连有 N 朵花，共有 N−1 条枝干将花儿连在一起，并且未修剪时每朵花都不是孤立的。每朵花都有一个 “美丽指数”，该数越大说明这朵花越漂亮，也有 “美丽指数” 为负数的，说明这朵花看着都让人恶心。所谓 “修剪”，意为：去掉其中的一条枝条，这样一株花就成了两株，扔掉其中一株。经过一系列 “修剪 “之后，还剩下最后一株花（也可能是一朵）。老师的任务就是：通过一系列 “修剪”（也可以什么 “修剪” 都不进行），使剩下的那株（那朵）花卉上所有花朵的 “美丽指数” 之和最大。

老师想了一会儿，给出了正解。小明见问题被轻易攻破，相当不爽，于是又拿来问你。

### 输入描述

第一行一个整数 n (1≤N≤2×104)。表示原始的那株花卉上共 n 朵花。

第二行有 n 个整数，第 i 个整数表示第 i 朵花的美丽指数。

接下来 n−1 行每行两个整数 a,b(1≤a,b≤n)，表示存在一条连接第 a 朵花和第 b 朵花的枝条。

### 输出描述

一个数，表示一系列 “修剪” 之后所能得到的 “美丽指数” 之和的最大值。保证绝对值不超过 2147483647。

### 样例

```
7
-1 -1 -1 1 1 1 0
1 4
2 5
3 6
4 7
5 7
6 4
```

输出：

```
3
```

说明：选择 4、7、6、5 节点构成的子树，所得到的子树和最大。

### 题解（树形 DP 模板题）

1. **状态方程定义**：定义 f[i] 表示以 i 为根节点的子树中点权最大的一颗子树。
2. **状态初始化**：f[i]=w[i]（至少选择 i 节点本身）。
3. **状态转移方程**：f[i]=w[i]+∑umax(0,f[u])（若子节点 u 的权值为正，则选择它）。

### 代码

#### Java

```Java
import java.util.*;

public class Main {
    static final int N = 20010;
    static int[] f = new int[N];
    static int[] w = new int[N];
    static int n, res;
    static List<Integer>[] g = new ArrayList[N];

    static void dfs(int u, int fa) {
        f[u] = w[u];
        for (int x : g[u]) {
            if (x == fa) continue;
            dfs(x, u);  // 更新子节点信息
            f[u] += Math.max(0, f[x]);  // 用子节点信息更新父节点
        }
        res = Math.max(res, f[u]);  // 更新最大值
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        n = scanner.nextInt();
        res = Integer.MIN_VALUE;  // 要初始化为最小值
        for(int i = 1; i <= n; i++) {
            w[i] = scanner.nextInt();
            g[i] = new ArrayList<>();
        }
        int a, b;
        for(int i = 1; i < n; i++) {
            a = scanner.nextInt();
            b = scanner.nextInt();
            g[a].add(b);
            g[b].add(a);
        }
        dfs(1, 0);
        System.out.println(res);
    }
}
```

#### Python

```python
# 最大子树自己来
# 读取输入
n = int(input()) # 总节点数
w = [0] + list(map(int, input().split())) # 每个节点的值
# 两端连通的无向图
g = [[] for _ in range(n+1)]
for _ in range(n-1): # 只有 n-1 条边
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)

f = [0] * (n+1) # DP 以谁为根节点的时候的子树最大值
ans = -float('inf')
# DFS
def dfs(u, fa):
    global ans
    f[u] = w[u]
    for x in g[u]:
        if x == fa:
            continue # 不要走回到父节点
        dfs(x, u) # 往下移动 x 必然在 u 的下面
        if f[x] > 0:
            f[u] += f[x]
    ans = max(ans, f[u])
dfs(1, 0)
print(ans)
```

------

## 题目三：最大维护成本

在线测评链接：https://www.neituiya.com/oj/3/88

难度系数：5

### 题目描述

这天薯条哥在优化他以前做过的一个网络部署的项目，由于软件技术的提升，可以撤销部署网络中的某些节点，以简化网络并降低维护成本。但是，在撤销节点时，不能同时撤销原本直接相邻的两个节点。给定一个满二叉树结构的网络，每个节点上都标有一个数值，表示该节点的年度维护成本。现在要求撤销一些节点，使得可以节省最大的维护成本。

输入的网络以广度优先遍历的方式给出，每个节点都有一个非负整数值表示其年度维护成本。若某个节点不存在，则以 0 表示。每个数值的范围为 0 到 1000。

### 输入描述

输入第一行为一个正整数 n，表示后面有 n 个数值。其中 1≤n≤105

输入第二行为 n 个非负整数，表示网络节点每年的维护成本，按照满二叉树的广度优先遍历顺序给出。0 表示不存在该关联节点，0 只会存在于叶子节点上。

### 输出描述

输出能够节省的最大维护成本。

### 样例

输入：

```
7
5 3 5 0 6 0 1
```

输出：

```
12
```

说明：删除 1 号节点、5 号节点、7 号节点所减少的维护成本最大。

### 题解（树形 DP）

本题与 “没有上司的舞会” 状态转移方程一致，定义 f[i][0] 表示不删除节点 i，f[i][1] 表示删除节点 i。利用满二叉树性质：左子节点为 2i，右子节点为 2i+1，进行 DFS 遍历。

### 代码

#### Java

```java
import java.util.Scanner;

public class Main {
    static final int N = (int)1e5+10;
    static int n;
    static int[] w = new int[N];
    static int[][] f = new int[N][2];

    // 有向图遍历
    static void dfs(int u) {
        // 越界或者抵达不存在的节点，直接return
        if(u > n || w[u] == 0){
            return;
        }
        // 初始化选择u节点的初始值
        f[u][1] = w[u];
        for(int i = 0; i <= 1; i++){
            // 获取子节点对应编号
            int son = u * 2 + i;
            // 更新子节点信息
            dfs(son);
            // 利用子节点信息更新父节点
            f[u][0] += Math.max(f[son][1], f[son][0]);
            f[u][1] += f[son][0];
        }
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        n = scanner.nextInt();
        for(int i = 1; i <= n; i++) {
            w[i] = scanner.nextInt();
        }
        // 从根节点跑一遍dfs
        dfs(1);
        System.out.println(Math.max(f[1][0], f[1][1]));
    }
}
```

#### Python

```python
# 最大维护成本 不能删除相连的两个节点
# 输入
n = int(input()) # 节点数
w = [0] + list(map(int, input().split()))

# DP 方程
f = [[0, 0] for _ in range(2 * n + 10)]

def dfs(u):
    if u > n or w[u] == 0:
        return
    # 初始化
    f[u][1] = w[u]
    for i in range(2): # 找子节点编号 公式是下面第一行
        son = i + u * 2
        if son > n:
            continue # 防越界
        dfs(son)
        # 利用子节点信息更新父节点
        f[u][0] += max(f[son][0], f[son][1])
        f[u][1] += f[son][0]

dfs(1)
print(max(f[1][0], f[1][1]))
```

------

