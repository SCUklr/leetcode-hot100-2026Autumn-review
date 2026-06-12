# **Day 37 堆贪心**

### 反悔贪心（Regret Greedy）

在经典的贪心算法中，每一步都选择当前情况下最优的选项，而不考虑未来的情况。而反悔贪心算法则会在某些情况下回溯，改变先前的选择，以实现更好的全局结果。其核心思想是在每一步选择时不仅仅关注当前的收益，还关注可能的损失，并在必要时进行调整。

反悔贪心算法的每一步，不仅考虑当前的最优选择，还考虑如果不采取这个选择，而采取次优选择，会带来多大的“损失”（即“反悔”）。如果这个“反悔”太大，那么算法可能会选择次优的选项，以便保留更好的选择用于未来。

主要的实现方式有两种：

1. **反悔堆**（笔试最常考）：  
   通过堆（小根堆）来维护当前贪心策略的最优解，若发现最优解不对，就退回上一步，更新最优解。由于堆的性质，使得堆的首数据一定是最优的，这就可以实现快速更新最优解。

2. **反悔自动机**：  
   设计一种反悔策略，使得随便一种贪心策略都可以得到正解。这一类题目技巧性比较强，固定套路性不强，需要多加练习，不过笔试最常考的反悔贪心还是以反悔堆的形式出现。

### Python heapq 用法速记（最小堆）—— 反悔贪心最常用工具



```Python
import heapq

heap = []                    # 就是一个普通的 list

heapq.heappush(heap, x)      # 插入元素，自动上浮保持堆性质 O(log n)
top = heapq.heappop(heap)    # 弹出并返回堆顶（当前最小元素）O(log n)
print(heap[0])               # 只看堆顶，不弹出

# 最常用技巧：用 tuple 实现多关键字排序
# heapq.heappush(heap, (价格, 已买次数, 下标))
# 自动先比价格，再比次数，再比下标
```

- heapq **默认是小根堆**（堆顶永远最小）
- 支持 tuple 多级比较（这就是反悔堆里“价格优先 + 次数优先”的核心）
- 自定义类时只需写 __lt__ 方法即可

### 典型例题 1：最大金币数

**思维贪心**  
**最大金币数(一)笔试使用指南**  
展示标签  
MIDDLE  
时间限制：1000ms  
空间限制：256M  

**题目描述**  
ak机很喜欢玩一款割草游戏，这次出了新的副本。这次副本中新增了 $$ 个任务，每一个任务都需要花费一个单位时间，每个任务都有自己的截至时间和获得固定的金币。  
ak机从1时刻开始开启副本，将持续在线玩 $$个单位时间。在任一时刻，ak机都可以选择编号1 到 $$ 的 $$ 个任务中的任意一个任务来完成。 由于ak机在每个单位时间里只能做 1 个任务，而每个任务都有一个截止日期。所以ak机可能不得不放弃一些任务来尽可能地获得最大的金币。  
对于第 $$ 个任务，有一个截止时间$$，如果ak机可以完成这个订单，那么他可以获的 $$ 个金币。 ak机想尽可能地获取更多的金币来购买更高级的装备，那么ak机该选择做哪些任务才能得到更多的金币呢？  

**输入描述**  
第1行包含一个整数$$  
接下来有$$行，每行包含两个以空格分隔的整数$$  

**输出描述**  
一行，包含一个整数，表示ak机所能拿到的最多金币。  

**样例1**  
输入  
```text
4
2 10
1 5
1 7
3 20
```
输出  
```text
37
```
**样例解释**  
在时刻1完成第3个任务  
在时刻2完成第1个任务  
在时刻3完成第4个任务  
所得的金币总数为 37  

**样例2**  
输入  
```text
5
2 2
4 3
1 1
3 2
3 2
```
输出  
```text
9
```

**题解：反悔贪心 + 小根堆**  
按截止时间升序排序，用小根堆维护当前已选任务的金币（堆顶是最小的金币，最容易被淘汰）。  
遍历每个任务时：  
- 若还能放入（堆大小 < d）→ 直接加入  
- 若堆满，当前金币 > 堆顶 → 反悔！弹出堆顶（淘汰最差任务），加入当前更好的任务  

**Python 代码（最终版）**  
```python
import heapq

n = int(input())
a = []
for _ in range(n):
    d, p = map(int, input().split())
    a.append((d, p))
a.sort()  # 按照截止日期排序

heap = []  # 小根堆，顶部是价值最小的任务
for d, p in a:
    if len(heap) < d:
        heapq.heappush(heap, p)
    else:
        if heap and heap[0] < p:
            heapq.heappop(heap)
            heapq.heappush(heap, p)

print(sum(heap))

```

**Java 代码**



```Java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[][] a = new int[n][2];
        for (int i = 0; i < n; i++) {
            a[i][0] = sc.nextInt();  // d
            a[i][1] = sc.nextInt();  // p
        }
        Arrays.sort(a, (x, y) -> x[0] - y[0]);  // 按截止时间升序

        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int[] task : a) {
            int d = task[0];
            int p = task[1];
            if (heap.size() < d) {
                heap.add(p);
            } else if (!heap.isEmpty() && heap.peek() < p) {
                heap.poll();
                heap.add(p);
            }
        }

        long res = 0;
        while (!heap.isEmpty()) {
            res += heap.poll();
        }
        System.out.println(res);
    }
}
```

### 典型例题 2：买粮食

**淘天】2024-4-3-第二题-买粮食笔试使用指南**  
展示标签  
MIDDLE  
时间限制：1000ms  
空间限制：256M  

**题目描述**  
军队每从一个国家移动到一个相邻国家就需要消耗1单位的粮食，每个国家都会售卖粮食，每单位价格为$$，ak哥可以购买任意单位的粮食。  
ak哥想要用最少的花费使得军队到达$$号国家，但是她希望每个国家的粮食不要购买太多，即重复吃一个国家粮食的次数的最大值最小。  
ak哥想知道一种他要到达$$号国家且满足上述条件的粮食购买方案。(如果有多种答案，可以输出任意一种)  

**输入描述**  
第一行输入一个整数$$表示国家个数。  
第二行输入$$个整数表示每个国家的粮食售价 $$  

**输出描述**  
输出一行整数表示答案  

**样例**  
输入  
```text
4
1 2 1 4
```
输出  
```text
2 0 1 0
```
**说明**  
在第1个国家购买2单位粮食花费2.  
在第2个国家购买0单位粮食花费0.  
在第3个国家购买1单位粮食，花费1。  
在第4个国家购买0单位粮食，花费0。此时花费为3，吃同一种粮食次数最多的1号国家的粮食，为2次  

**题解：反悔贪心 + 小根堆**  
每走一步（需要买1单位粮食），从前面所有已到达国家中选“价格最低 + 已买次数最少”的国家买。  
用小根堆维护所有候选国家，堆顶永远是最优的（价格优先，其次次数优先）。每次弹出、买1、更新次数、再压回 —— 就是“反悔”思想的体现（后面发现前面更便宜就多买一点）。

**Python 代码（最简元组版，推荐）**  
```python
import heapq

n = int(input())
a = list(map(int, input().split()))

heap = []           # (价格, 已买次数, 下标)
ans = [0] * n # 记录每个买几次

for i in range(n - 1):
    heapq.heappush(heap, (a[i], 0, i))
    price, cnt, idx = heapq.heappop(heap)
    ans[idx] += 1
    heapq.heappush(heap, (price, cnt + 1, idx)) # 难度不大但是参数很多 要记住每个干啥的

print(*ans)
```

**Java 代码**



```Java
import java.util.*;

class Node implements Comparable<Node> {
    int idx, val, cnt;
    public Node(int idx, int val, int cnt) {
        this.idx = idx;
        this.val = val;
        this.cnt = cnt;
    }
    @Override
    public int compareTo(Node other) {
        if (this.val != other.val) {
            return this.val - other.val;
        }
        return this.cnt - other.cnt;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int n = scanner.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) {
            a[i] = scanner.nextInt();
        }

        PriorityQueue<Node> heap = new PriorityQueue<>();
        int[] ans = new int[n];

        for (int i = 0; i < n - 1; i++) {
            heap.add(new Node(i, a[i], 0));
            Node top = heap.poll();
            top.cnt += 1;
            ans[top.idx] += 1;
            heap.add(top);
        }

        for (int i = 0; i < n; i++) {
            System.out.print(ans[i] + " ");
        }
    }
}
```



**Day 37 核心口诀**  
**反悔堆 = 用小根堆永远把“当前最差的”顶在堆顶，遇到更好的就踢掉它！**