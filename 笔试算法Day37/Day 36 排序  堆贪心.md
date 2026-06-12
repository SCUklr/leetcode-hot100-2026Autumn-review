# Day36 排序 / 堆贪心

2026.3.4

这一类题目的核心思想是：

> **通过排序确定处理顺序，再用贪心策略选择当前最优，从而得到全局最优解。**

很多时候题目可以抽象成：

- **资源有限（钱 / 操作次数 / 选择数量）**
- **目标最大化（买的数量 / 变成0的数量 / 价值最大）**

常见套路：

| 技术           | 作用                 |
| -------------- | -------------------- |
| 排序           | 让最优选择优先被处理 |
| 贪心           | 每一步做当前最优决策 |
| 堆（优先队列） | 维护一个动态最优集合 |

------

# 一、支付宝九五折（排序贪心）

## 题目描述

众所周知，在一些消费支付的场合中，往往有 **“支付宝九五折”** 的优惠。

薯条哥来到超市购买物品，一共有 **n 种物品**，每种物品只能买 **一个**。

其中：

- 有些物品支持 **支付宝九五折**
- 有些不支持

薯条哥支付宝余额为 **k 元**。

如果 **全部使用支付宝支付**，问 **最多能买多少件商品**。

------

## 输入格式

三行输入：

```
n k
价格数组
是否支持优惠
```

说明：

- `n`：商品数量
- `k`：余额
- 第二行：每个商品价格
- 第三行：长度为 n 的字符串
  - `1` 表示支持 **95折**
  - `0` 表示不支持

------

## 示例

输入：

```
3 975
1000 500 500
001
```

输出：

```
2
```

解释：

```
商品1: 1000 不打折
商品2: 500 不打折
商品3: 500 打95折 → 475
```

价格变为：

```
1000, 500, 475
```

排序：

```
475, 500, 1000
```

先买：

```
475 + 500 = 975
```

可以买 **2 件**

------

## 解题思路

核心：

**为了买更多商品 → 优先买最便宜的**

步骤：

1. 遍历商品
2. 若支持优惠 → 价格 ×0.95
3. 排序
4. 从小到大累加
5. 超过预算停止

时间复杂度：

```
O(n log n)
```

------

## Python 实现

```python
n, k = map(int, input().split())
a = list(map(int, input().split()))
s = input()

for i in range(n):
    if s[i] == '1':
        a[i] *= 0.95

a.sort()

res = 0
cost = 0

for x in a:
    cost += x
    if cost > k:
        break
    res += 1

print(res)
```

------

## Java 实现

```java
import java.util.*;

public class Main {
    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        double k = sc.nextDouble();

        double[] a = new double[n];

        for(int i = 0; i < n; i++){
            a[i] = sc.nextDouble();
        }

        String s = sc.next();

        for(int i = 0; i < n; i++){
            if(s.charAt(i) == '1'){
                a[i] = a[i] * 0.95;
            }
        }

        Arrays.sort(a);

        int res = 0;
        double cost = 0;

        for(double x : a){
            cost += x;
            if(cost > k) break;
            res++;
        }

        System.out.println(res);
    }
}
```

------

# 二、数组0的个数（排序贪心）

## 题目描述

给定数组 `a`，可以进行 **最多 k 次操作**。

每次操作：

```
任选一个元素 +1 或 -1
```

目标：

```
最终数组中 0 的数量最多
```

------

## 输入

```
n k
数组
```

------

## 示例

输入

```
4 5
-2 3 -2 9
```

输出

```
2
```

解释：

把元素变成 0 的操作次数：

```
|-2| = 2
|3| = 3
|-2| = 2
|9| = 9
```

排序：

```
2,2,3,9
```

操作：

```
2 + 2 = 4 ≤ 5
```

所以可以变 **2 个 0**

------

## 解题思路

关键观察：

把数变成 0 需要：

```
|a[i]| 次操作
```

于是问题变成：

> 用 **k 次操作**
> **最多能消除多少个 |a[i]|**

步骤：

1. 数组取绝对值
2. 排序
3. 贪心累加
4. 超过 k 停止

------

## Python 实现

```python
n, k = map(int, input().split())
a = list(map(int, input().split()))

a = [abs(x) for x in a]

a.sort()

res = 0
cost = 0

for x in a:
    cost += x
    if cost > k:
        break
    res += 1

print(res)
```

------

## Java 实现

```java
import java.util.*;

public class Main {
    public static void main(String[] args){

        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        int k = sc.nextInt();

        int[] a = new int[n];

        for(int i = 0; i < n; i++){
            a[i] = Math.abs(sc.nextInt());
        }

        Arrays.sort(a);

        int res = 0;
        int cost = 0;

        for(int x : a){
            cost += x;
            if(cost > k) break;
            res++;
        }

        System.out.println(res);
    }
}
```

------

# 三、优秀题解（排序 + 堆贪心）

## 题目描述

薯条哥写了 **n 篇题解**

每篇题解有：

```
点赞数 a[i]
收藏数 b[i]
```

需要选 **k 篇题解**

定义优秀程度：

```
(点赞数之和) × (所选题解收藏数最小值)
```

求最大值。

------

## 输入

```
n k
点赞数组
收藏数组
```

------

## 示例

输入

```
4 2
1 2 3 4
3 4 2 1
```

输出

```
10
```

解释：

选择：

```
题解2 + 题解3
点赞和 = 5
收藏最小 = 2
```

结果：

```
5 × 2 = 10
```

------

# 解法一（排序 + 堆）

核心思想：

如果当前收藏是最小值：

```
结果 = 当前收藏 × 选的k个点赞之和
```

所以：

1. 按收藏 **降序排序**
2. 维护 **k 个最大的点赞**
3. 用 **小根堆维护点赞**

------

## Python（堆）

```python
import heapq

n, k = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

c = list(zip(b, a))
c.sort(reverse=True)

heap = []
sum_like = 0
ans = 0

for fav, like in c:

    if len(heap) < k:
        heapq.heappush(heap, like)
        sum_like += like
    else:
        if like > heap[0]:
            sum_like -= heapq.heappop(heap)
            heapq.heappush(heap, like)
            sum_like += like

    if len(heap) == k:
        ans = max(ans, sum_like * fav)

print(ans)
```

------

## Java（堆）

```java
import java.util.*;

public class Main {

    public static void main(String[] args){

        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        int k = sc.nextInt();

        int[] like = new int[n];
        int[] fav = new int[n];

        for(int i=0;i<n;i++) like[i]=sc.nextInt();
        for(int i=0;i<n;i++) fav[i]=sc.nextInt();

        int[][] c = new int[n][2];

        for(int i=0;i<n;i++){
            c[i][0]=fav[i];
            c[i][1]=like[i];
        }

        Arrays.sort(c,(x,y)->y[0]-x[0]);

        PriorityQueue<Integer> heap = new PriorityQueue<>();

        long sum = 0;
        long ans = 0;

        for(int i=0;i<n;i++){

            int likeVal = c[i][1];

            if(heap.size()<k){
                heap.add(likeVal);
                sum+=likeVal;
            }
            else if(likeVal>heap.peek()){
                sum-=heap.poll();
                heap.add(likeVal);
                sum+=likeVal;
            }

            if(heap.size()==k){
                ans=Math.max(ans,sum*c[i][0]);
            }
        }

        System.out.println(ans);
    }
}
```

------

# 解法二（不用堆，更容易理解）

思路：

1. 按收藏降序
2. 每次把当前点赞加入
3. 保留 **最大的 k 个点赞**

实现方法：

```
每次排序点赞列表
```

复杂度稍高：

```
O(n² log n)
```

但更容易理解。

------

## Python（简单版）

```python
n,k=map(int,input().split())

a=list(map(int,input().split()))
b=list(map(int,input().split()))

c=list(zip(b,a))
c.sort(reverse=True)

likes=[]

ans=0

for fav,like in c:

    likes.append(like)
    likes.sort(reverse=True)

    if len(likes)>=k:

        top=sum(likes[:k])
        ans=max(ans,top*fav)

print(ans)
```

------

## Java（简单版）

```java
import java.util.*;

public class Main {

    public static void main(String[] args){

        Scanner sc = new Scanner(System.in);

        int n=sc.nextInt();
        int k=sc.nextInt();

        int[] like=new int[n];
        int[] fav=new int[n];

        for(int i=0;i<n;i++) like[i]=sc.nextInt();
        for(int i=0;i<n;i++) fav[i]=sc.nextInt();

        int[][] c=new int[n][2];

        for(int i=0;i<n;i++){
            c[i][0]=fav[i];
            c[i][1]=like[i];
        }

        Arrays.sort(c,(x,y)->y[0]-x[0]);

        List<Integer> list=new ArrayList<>();

        long ans=0;

        for(int i=0;i<n;i++){

            list.add(c[i][1]);

            list.sort(Collections.reverseOrder());

            if(list.size()>=k){

                long sum=0;

                for(int j=0;j<k;j++){
                    sum+=list.get(j);
                }

                ans=Math.max(ans,sum*c[i][0]);
            }
        }

        System.out.println(ans);
    }
}
```

------

# Day36 总结

排序 / 堆贪心题常见套路：

### 1 排序 + 贪心

典型场景：

```
预算 / 操作次数 / 时间限制
```

策略：

```
优先选择代价最小的
```

例题：

```
支付宝95折
数组变0
```

------

### 2 排序 + 堆

典型场景：

```
维护前k大 / 前k小
```

策略：

```
用小根堆维护前k个最大值
```

例题：

```
优秀题解
```

------

