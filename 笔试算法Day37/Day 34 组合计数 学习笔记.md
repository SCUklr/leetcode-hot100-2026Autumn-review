# Day 34 组合计数 学习笔记

（2025-02-28）

## 1. 核心公式与递推

- **组合数定义**：  
  C(n, k) = n! / (k! × (n-k)!)  
  表示从 n 个不同元素中选 k 个的方案数（不考虑顺序）

- **经典递推公式**（杨辉三角 / DP 形式）：  
  C(n, k) = C(n-1, k) + C(n-1, k-1)  
  边界：C(n, 0) = 1, C(n, n) = 1, C(n, k) = 0 (k<0 或 k>n)

- 最难的部分：**把实际问题抽象成“从某集合中选多少个”的组合计数**，公式本身不难。

## 2. 组合数（一）—— 小范围 n 的预处理法（DP / 杨辉三角）

**适用场景**：  
n ≤ 2000 左右，q ≤ 10^5，多组询问  
时间：O(N² + q) ≈ O(2000²) ≈ 4e6，可接受  
空间：O(N²) ≈ 2000×2000×4 ≈ 16MB，可接受

**思路**：  
预计算所有 C(i,j) (0≤j≤i≤N)，用二维数组存储  
每次询问直接查表 O(1)

**Java 模板**
```java
import java.util.Scanner;

public class Main {
    static final int MOD = 1000000007;
    static final int N = 2010;
    static int[][] f = new int[N+10][N+10];

    public static void main(String[] args) {
        for (int i = 0; i <= 2000; i++) {
            for (int j = 0; j <= i; j++) {
                if (j == 0) f[i][j] = 1;
                else f[i][j] = (f[i-1][j] + f[i-1][j-1]) % MOD;
            }
        }

        Scanner scanner = new Scanner(System.in);
        int q = scanner.nextInt();
        while (q-- > 0) {
            int n = scanner.nextInt();
            int m = scanner.nextInt();
            System.out.println(f[n][m]);
        }
        scanner.close();
    }
}
```

**Python (PyPy 推荐) 模板**
```python
MOD = 10**9 + 7
N = 2000
f = [[0] * (N+10) for _ in range(N+10)]

for i in range(N+1):
    for j in range(i+1):
        if j == 0:
            f[i][j] = 1
        else:
            f[i][j] = (f[i-1][j] + f[i-1][j-1]) % MOD

q = int(input().strip())
for _ in range(q):
    n, m = map(int, input().strip().split())
    print(f[n][m])
```

**注意**：需处理 k > n 的情况（输出 0），模板中未显式判断，实际提交建议加上。

## 3. 组合数（二）—— 大范围 n 的阶乘 + 逆元法

**适用场景**：  
n ≤ 10^5 ~ 10^6，q ≤ 10^5  
时间：预处理 O(N log MOD)，查询 O(1)  
空间：O(N)

**思路**：  
利用模意义下除法 = 乘逆元  
C(n,k) ≡ fac[n] × ifac[k] × ifac[n-k]  (mod MOD)  
fac[i] = i! % MOD  
ifac[i] = (i!)⁻¹ % MOD，用快速幂求每个 i 的逆元，或递推求逆阶乘

**Java 模板**

```java
import java.util.Scanner;

public class Main {
    static final int mod = (int)1e9 + 7;
    static final int N = (int)1e5 + 10;
    static long[] fac = new long[N], ifac = new long[N];

    static long qmi(long a, long b) {
        long res = 1;
        while (b > 0) {
            if ((b & 1) == 1) res = res * a % mod;
            a = a * a % mod;
            b >>= 1;
        }
        return res;
    }

    static long C(int a, int b) {
        if (b < 0 || b > a) return 0;
        return fac[a] * ifac[b] % mod * ifac[a - b] % mod;
    }

    public static void main(String[] args) {
        fac[0] = ifac[0] = 1;
        for (int i = 1; i < N; i++) {
            fac[i] = fac[i - 1] * i % mod;
            ifac[i] = ifac[i - 1] * qmi(i, mod - 2) % mod;
        }
        Scanner sc = new Scanner(System.in);
        int q = sc.nextInt();
        while (q-- > 0) {
            int n = sc.nextInt();
            int m = sc.nextInt();
            System.out.println(C(n, m));
        }
    }
}
```

**Python 模板**
```python
mod = 10**9 + 7
N = 10**5 + 10
fac = [0]*N
ifac = [0]*N

def qmi(a, b):
    res = 1
    while b > 0:
        if b & 1:
            res = res * a % mod
        a = a * a % mod
        b >>= 1
    return res

def C(a, b):
    if b < 0 or b > a: return 0
    return fac[a] * ifac[b] % mod * ifac[a - b] % mod

fac[0] = ifac[0] = 1
for i in range(1, N):
    fac[i] = fac[i - 1] * i % mod
    ifac[i] = ifac[i - 1] * qmi(i, mod - 2) % mod

q = int(input())
for _ in range(q):
    n, m = map(int, input().split())
    print(C(n, m))
```

**小优化**：ifac 可以反向递推计算（从 N-1 到 0），更快一点，但当前写法已经足够。

## 4. 奇妙糖果 —— 组合计数 + 乘法原理 应用题

**问题本质**：  
n 颗糖果，k 为参数，每种糖果（共 50 种）出现次数必须是 k 的倍数（0,k,2k,...），求**非空**子序列方案数 mod 10⁹+7

**思路**：  
- 统计每种糖果出现次数 cnts[i]  
- 对于第 i 种糖果，可选次数：0, k, 2k, ..., ≤ cnts[i]  
- 每种糖果的合法选法数：sum C(cnts[i], j) for j = 0, k, 2k, ...  
- 总方案 = 所有糖果合法选法数的**乘积**（乘法原理）  
- 最后 -1（去掉空集）

**Python 模板**（最完整版）
```python
mod = 10**9 + 7
N = 10**5 + 10
fac = [0]*N
ifac = [0]*N
cnts = [0]*51

def qmi(a, b):
    res = 1
    while b > 0:
        if b & 1:
            res = res * a % mod
        a = a * a % mod
        b >>= 1
    return res

def C(a, b):
    if b < 0 or b > a: return 0
    return fac[a] * ifac[b] % mod * ifac[a - b] % mod

fac[0] = ifac[0] = 1
for i in range(1, N):
    fac[i] = fac[i - 1] * i % mod
    ifac[i] = ifac[i - 1] * qmi(i, mod - 2) % mod

n, k = map(int, input().split())
w = list(map(int, input().split()))
for x in w:
    cnts[x] += 1

res = 1
for i in range(1, 51):
    if cnts[i] < k: continue
    total = 0
    for j in range(0, cnts[i]+1, k):
        total = (total + C(cnts[i], j)) % mod
    res = (res * total) % mod

res = (res - 1 + mod) % mod
print(res)
```

**关键点**：  
- 糖果种类固定 50 种 → cnts[1..50]  
- 内层枚举步长 k，次数不多（cnts[i]/k ≤ 1000 左右）  
- 乘法原理 + 减空集 是经典套路

#### 总结对比表

| 题目         | n 范围        | 方法            | 预处理   | 查询 | 备注                     |
| ------------ | ------------- | --------------- | -------- | ---- | ------------------------ |
| 组合数（一） | ≤ 2000        | 二维 DP         | O(N²)    | O(1) | 内存稍大                 |
| 组合数（二） | ≤ 10⁵~10⁶     | 阶乘 + 逆元     | O(N log) | O(1) | 当前最通用模板           |
| 奇妙糖果     | n≤10⁵, 种类50 | 逆元 + 乘法原理 | O(N log) | 枚举 | 组合数在实际问题中的应用 |

