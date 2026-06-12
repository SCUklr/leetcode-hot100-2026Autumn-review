# Day 35 中位数贪心（加权中位数+前缀和）

2026.3.1

## 原理概述

中位数贪心是一类经典问题的核心思想：在数轴上有一系列点，要找一个点使得所有点到该点的距离之和最小，这个最优位置就是这些点的中位数。  
对于加权情况（每个点有不同权重），最优位置是加权中位数——按坐标排序后，累计权重首次达到或超过总权重一半的位置。  
这类问题通常需要排序，并利用中位数的性质来最小化绝对差值和。

---

## 例题一：货仓选址
**在线测评链接**：https://www.neituiya.com/oj/3/193  
**难度系数**：4  

### 题目描述
在一条数轴上有 N 家商店，它们的坐标分别为 A₁, A₂, ..., Aₙ。现在需要在数轴上建立一家货仓，每天清晨从货仓到每家商店运送一车商品。求把货仓建在何处，可以使得货仓到每家商店的距离之和最小。

### 输入描述
第一行输入整数 N (2 ≤ N ≤ 10⁵)。  
第二行 N 个整数 A₁, A₂, ..., Aₙ (−10⁹ ≤ Aᵢ ≤ 10⁹)。

### 输出描述
输出一个整数，表示距离之和的最小值。

### 样例
输入：
```
4
6 2 9 1
```
输出：
```
12
```
样例说明：选在 A₁ 建仓，距离之和为 0+4+3+5=12。

### 题解
这是中位数贪心的模板题。将商店坐标排序后，取中位数（若 N 为偶数，中间两个任意一个均可）作为货仓位置，然后计算所有点到中位数的距离之和即可。

### Python 代码
```python
n = int(input())
a = list(map(int, input().split()))
a.sort()
mid = a[n // 2]          # 中位数
res = sum(abs(x - mid) for x in a)
print(res)
```

### Java 代码
```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        Arrays.sort(a);
        int mid = a[n / 2];
        long res = 0;
        for (int x : a) res += Math.abs(x - mid);
        System.out.println(res);
    }
}
```

---

## 例题二：ak机打游戏
**在线测评链接**：https://www.neituiya.com/oj/3/195  
**难度系数**：6  

### 题目描述
ak机有 n 个游戏角色，每个角色的攻击力不同。他有活动道具，可以指定一个角色将攻击力 +1 或 -1，但每个角色每次操作消耗的道具数量不同。他希望将所有角色的攻击力都设为相等值，求最少消耗的道具数量。

### 输入描述
第一行输入整数 n (2 ≤ n ≤ 10⁵)。  
第二行 n 个整数 a₁, a₂, ..., aₙ (1 ≤ aᵢ ≤ 10⁶)，表示初始攻击力。  
第三行 n 个整数 b₁, b₂, ..., bₙ (1 ≤ bᵢ ≤ 10⁶)，表示对第 i 个角色操作一次消耗的道具数量。

### 输出描述
输出一个整数，表示最小所需的活动道具数量。

### 样例
输入：
```
4
1 3 5 8
1 2 1 10
```
输出：
```
20
```
样例解释：将所有角色的攻击力都变成 8，消耗为 7×1 + 5×2 + 3×1 = 20。

### 题解
本题是加权中位数问题。将角色按攻击力排序，并累计权重，当累计权重大于总权重的一半时，当前攻击力即为目标值。然后计算加权距离和。

### Python 代码
```python
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

# 按攻击力排序，同时绑定权重
roles = sorted(zip(a, b))
total_weight = sum(b)
half = total_weight / 2

acc = 0
target = 0
for ai, bi in roles:
    acc += bi
    if acc > half:
        target = ai
        break

cost = 0
for ai, bi in roles:
    cost += bi * abs(ai - target)
print(cost)
```

### Java 代码
```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        int[] b = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        for (int i = 0; i < n; i++) b[i] = sc.nextInt();

        // 创建索引数组并按a排序
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        Arrays.sort(idx, (i, j) -> Integer.compare(a[i], a[j]));

        long total = 0;
        for (int w : b) total += w;
        long half = (total + 1) / 2;  // 避免浮点数

        long acc = 0;
        int target = 0;
        for (int i = 0; i < n; i++) {
            int id = idx[i];
            acc += b[id];
            if (acc >= half) {
                target = a[id];
                break;
            }
        }

        long res = 0;
        for (int i = 0; i < n; i++) {
            res += (long) b[i] * Math.abs(a[i] - target);
        }
        System.out.println(res);
    }
}
```

---

## 例题三：最小移动距离
**在线测评链接**：https://www.neituiya.com/oj/3/192  
**难度系数**：7  

### 题目描述
给出 N 个点，第 i 个点的高度为 Hᵢ。ak机可以自由移动点的高度。他希望移动这些点，使它们恰好有两个不同的高度。求需要移动点的距离最小总和。

### 输入描述
第一行输入整数 N (2 ≤ N ≤ 10⁵)。  
第二行 N 个整数 Hᵢ (−10⁹ ≤ Hᵢ ≤ 10⁹)。

### 输出描述
输出一个整数，表示最小移动距离总和。

### 样例
输入：
```
5
1 2 3 4 5
```
输出：
```
3
```
样例解释：H₁ 和 H₃ 移动到 H₂ 位置处，H₄ 和 H₅ 归为一点。移动距离为 1+0+1+1+0=3。

### 题解
问题转化为：将数组分成两个子数组，每个子数组内的点移动到同一高度（该子数组的中位数），使得总移动距离最小。  
排序后枚举分割点，将数组分为左右两部分，分别计算各自点到中位数的距离和。利用前缀和可以在 O(1) 内得到任意区间内所有点到中位数的距离和。注意特例：所有点高度相同，则答案为 1（只需移动一个点至相邻高度）。

### Python 代码
```python
n = int(input())
H = list(map(int, input().split()))
H.sort()

# 前缀和
pref = [0] * (n + 1)
for i in range(n):
    pref[i + 1] = pref[i] + H[i]

def get_cost(l, r):
    # 计算区间 [l, r] 内所有点移动到该区间中位数的距离和
    length = r - l + 1
    mid = l + length // 2   # 中位数下标
    left_cnt = mid - l
    right_cnt = r - mid
    left_sum = pref[mid] - pref[l]
    right_sum = pref[r + 1] - pref[mid + 1]
    # 中位数左侧贡献：left_cnt * H[mid] - left_sum
    # 中位数右侧贡献：right_sum - right_cnt * H[mid]
    return (left_cnt * H[mid] - left_sum) + (right_sum - right_cnt * H[mid])

# 枚举分割点，将数组分为 [0..i] 和 [i+1..n-1]
ans = float('inf')
for i in range(n - 1):
    cost = get_cost(0, i) + get_cost(i + 1, n - 1)
    ans = min(ans, cost)

# 所有点高度相同的情况
if H[0] == H[-1] and ans == 0:
    print(1)
else:
    print(ans)
```

### Java 代码
```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] H = new int[n];
        for (int i = 0; i < n; i++) H[i] = sc.nextInt();
        Arrays.sort(H);

        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) pref[i + 1] = pref[i] + H[i];

        long ans = Long.MAX_VALUE;
        for (int i = 0; i < n - 1; i++) {
            long cost = getCost(H, pref, 0, i) + getCost(H, pref, i + 1, n - 1);
            ans = Math.min(ans, cost);
        }

        if (H[0] == H[n - 1] && ans == 0) {
            System.out.println(1);
        } else {
            System.out.println(ans);
        }
    }

    private static long getCost(int[] H, long[] pref, int l, int r) {
        int len = r - l + 1;
        int mid = l + len / 2;
        int leftCnt = mid - l;
        int rightCnt = r - mid;
        long leftSum = pref[mid] - pref[l];
        long rightSum = pref[r + 1] - pref[mid + 1];
        return (long) leftCnt * H[mid] - leftSum + (rightSum - (long) rightCnt * H[mid]);
    }
}
```