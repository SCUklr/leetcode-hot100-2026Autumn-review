# Day 32 乘法原理

2026.2.26

## 乘法原理基础

**乘法原理**：如果完成一件事，需要分几步走，而每一步都分别有 \(x, y, n, m\) 种可能，那我们完成这件事就一共有 \(x \times y \times n \times m\) 种可能。

**生活例子**：  
去饭店吃饭分两步，第一步选择交通工具（4种方法），第二步选吃的（5种选择），总可能数 = \(4 \times 5 = 20\) 种。

这一类算法很少单独考察，大多结合**贡献法计数、组合数学、快速幂**等考点。

---

## LeetCode 2750. 将数组划分成若干好子数组的方式（难度：5）

**题解**：乘法原理  
每个好子数组只能含1个1。先统计每两个1之间0的个数 \(x\)，则有 \(x+1\) 种分割方法，用乘法原理累乘即可。

**Java 代码**
```java
class Solution {
    public int numberOfGoodSubarraySplits(int[] nums) {
        final long MOD = (long) 1e9 + 7;
        long ans = 1;
        int pre = -1, n = nums.length;
        for (int i = 0; i < n; i++) {
            if (nums[i] == 0) continue;  // 是0的话，就直接跳过
            if (pre >= 0) ans = ans * (i - pre) % MOD;  // 根据两个1之间的间隔数量，利用乘法原理来更新答案
            pre = i;  // 更新当前1的位置
        }
        return pre < 0 ? 0 : (int) ans;
    }
}
```

**Python 代码**
```python
class Solution:
    def numberOfGoodSubarraySplits(self, nums):
        MOD = 10**9 + 7
        ans = 1
        pre = -1
        n = len(nums)
        for i in range(n):
            if nums[i] == 0: continue  # 是0的话，就直接跳过
            if pre >= 0: ans = ans * (i - pre) % MOD  # 根据两个1之间的间隔数量，利用乘法原理来更新答案
            pre = i  # 更新当前1的位置
        return 0 if pre < 0 else ans
```

---

## LeetCode 2147. 分隔长廊的方案数（难度：6）

**题解**：乘法原理（2750加强版）  
统计座位数 `cnt`，若为0或奇数则返回0。否则统计每两个座位之间空位的距离，用乘法原理累乘。

**Java 代码**
```java
public class Solution {
    public int numberOfWays(String corridor) {
        int cnt = 0;
        for (char ch : corridor.toCharArray()) {
            if (ch == 'S') {
                cnt++;
            }
        }
        if (cnt == 0 || (cnt & 1) != 0) {
            return 0;
        }
        int res = 1, mod = 1000000007, num = 0, pre = -1;
        int n = corridor.length();
        for (int i = 0; i < n; i++) {
            char ch = corridor.charAt(i);
            if (ch == 'S') {
                num++;
                if (num % 2 == 0) {
                    pre = i;
                } else if (num > 1) {
                    res = (int) ((long) res * (i - pre) % mod);
                }
            }
        }
        return res;
    }
}
```

**Python 代码**
```python
class Solution:
    def numberOfWays(self, corridor: str) -> int:
        cnt = corridor.count('S')
        if cnt == 0 or cnt % 2 != 0:
            return 0
        res, mod, num, pre = 1, 10**9 + 7, 0, -1
        n = len(corridor)
        for i in range(n):
            ch = corridor[i]
            if ch == 'S':
                num += 1
                if num % 2 == 0:
                    pre = i
                elif num > 1:
                    res = (res * (i - pre)) % mod
        return res
```

---

## 笔试题1：二元组(一)（难度：5）

**题解**：乘法原理计数  
统计 1~n 和 1~m 中余数 0~4 的个数，然后按 `(0,0)`、`(1,4)`、`(2,3)`、`(3,2)`、`(4,1)` 五种情况用乘法原理累乘。

**Java 代码**
```java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int n = scanner.nextInt();
        int m = scanner.nextInt();
        long res = 0;
        int[] a = new int[5];
        int[] b = new int[5];

        for (int i = 0; i < 5; i++) {
            a[i] = n / 5;
            b[i] = m / 5;
        }
        for (int i = n % 5; i > 0; i--) {  //多出来n%5个数 累加答案 比如n=6 有2个%5==1的数
            a[i]++;
        }
        for (int i = m % 5; i > 0; i--) {
            b[i]++;
        }
        for (int i = 0; i < 5; i++) {
            int j = (5 - i) % 5;
            res += (long) a[i] * b[j];
        }
        System.out.println(res);
    }
}
```

**Python 代码**
```python
n, m = map(int, input().split())
res = 0
a = [n // 5] * 5
b = [m // 5] * 5
for i in range(1, n % 5 + 1):  #多出来n%5个数 累加答案 比如n=6 有2个%5==1的数
    a[i] += 1
for i in range(1, m % 5 + 1):
    b[i] += 1
for i in range(5):
    j = (5 - i) % 5
    res += a[i] * b[j]
print(res)
```

---

## 笔试题2：k排列(一)（难度：6）

**题解**：乘法原理 + 哈希表计数  
用哈希表统计每个数字出现次数，从1开始枚举 k，方案数 = 前缀乘积（freq[1] × freq[2] × ... × freq[k]）。

**Java 代码**
```java
import java.util.*;

public class Main {
    private static final int mod = 1000000007;
    private static Map<Integer, Integer> cnts = new HashMap<>();

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int n = scanner.nextInt();
        for (int i = 0; i < n; i++) {
            int x = scanner.nextInt();
            cnts.put(x, cnts.getOrDefault(x, 0) + 1);
        }
        long res = 0, num = 1;
        for (int i = 1; i <= n; i++) {
            if (!cnts.containsKey(i)) {  //数组中不存在数字i
                break;
            }
            num = (num * cnts.get(i)) % mod;  //计算子序列中i排列的方案数
            res = (res + num) % mod;
        }
        System.out.println(res);
    }
}
```

**Python 代码**
```python
from collections import defaultdict
mod = 10**9 + 7
cnts = defaultdict(int)
n = int(input())
for x in (list(map(int,input().split()))):
    cnts[x] += 1
res = 0
num = 1
for i in range(1, n + 1):
    if i not in cnts:  #数组中不存在数字i
        break
    num = (num * cnts[i]) % mod  #计算子序列中i排列的方案数
    res = (res + num) % mod
print(res)
```

---

## 笔试题3：子序列的方案数（难度：6）

**题解**：贡献法计数 + 乘法原理  
把 A 排序后，枚举每个位置 i（以 a[i] 为 X 的最大值），用 `2^i` 计算 X 的方案数，用二分找到 B 中 >= a[i] 的个数，计算 Y 的方案数 `2^{n-j}-1`，两者相乘累加。

**Java 代码**
```java
import java.util.Arrays;
import java.util.Scanner;

public class Main {
    private static final int MOD = (int) (1e9 + 7);

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int n = scanner.nextInt();
        int[] a = new int[n];
        int[] b = new int[n];
        int[] pow2 = new int[n + 1]; // 2 的幂次

        for(int i = 0; i < n; i++) {
            a[i] = scanner.nextInt();
        }
        for(int i = 0; i < n; i++) {
            b[i] = scanner.nextInt();
        }
        
        pow2[0] = 1;
        for(int i = 1; i <= n; i ++) {
            pow2[i] = (pow2[i - 1] * 2) % MOD;
        }
        
        Arrays.sort(a);
        Arrays.sort(b);
        
        int res = 0;
        for(int i = 0; i < n; i ++) {
            int l = 0, r = n - 1;  // 在b数组中找到第一个>=a[i]的位置j
            while(l < r) {
                int mid = (l + r) / 2;
                if(b[mid] >= a[i]){
                    r = mid;
                } else {
                    l = mid + 1;
                }
            }
            if(b[l] >= a[i]) {
                long choose = ((long) pow2[i] * (pow2[n - l] - 1)) % MOD; // 选择a[i]作为子序列的方案数
                res = (int) ((res + choose) % MOD);
            }
        }
        System.out.println(res);
        scanner.close();
    }
}
```

**Python 代码**
```python
N = int(1e5) + 10
MOD = int(1e9) + 7

n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

pow2 = [1] * (n+1)
for i in range(1, n+1):
    pow2[i] = (2 * pow2[i-1]) % MOD

# 排序数组
a.sort()
b.sort()

res = 0
for i in range(n):
    l, r = 0, n - 1  # 在b数组中找到第一个>=a[i]的位置j
    while l < r:
        mid = (l + r) // 2
        if b[mid] >= a[i]:
            r = mid
        else:
            l = mid + 1
    if b[l] >= a[i]:  # 更新方案数
        choose = (pow2[i] * (pow2[n - l] - 1)) % MOD  # 选择a[i]作为子序列的方案数
        res = (res + choose) % MOD

print(res)
```

---

**今日重点总结**  
- 乘法原理核心：**每一步独立选择 → 直接相乘**  
- 常见技巧：前缀乘积、2^k 预处理、贡献法（按最大值/最小值枚举）  
- 所有题目答案都对 \(10^9+7\) 取模，注意 `long` / `long long` 防止溢出。



