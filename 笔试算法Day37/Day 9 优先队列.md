# Day 9 优先队列

```py
import heapq

heapq.heappush(l, a[i])
heapq.heappop(l)
```

优先队列就是借用heapq伪装成堆，每次pop最小值

如果你想pop最大值就用负数

**逻辑上：** 这种数据结构叫 **优先队列（Priority Queue）**。它的定义是：不按先进先出，而是按“优先级”出队。

**物理实现上：** **堆（Heap）** 是实现优先队列最最高效的方式（入队出队都是 $O(\log N)$）。

**工具库上：** `heapq` 是 Python 提供的专门操作**堆**的工具包。

除了正负号，你还可以用**元组**来定义复杂的“优先级”：

- `heapq.heappush(heap, (priority, task_name))`
- 这依然是 pop 最小值，但它会先比 `priority`，如果优先级一样，再比 `task_name` 的字符串顺序。



## 0. 核心数据结构：堆 (Heap)

在 Python 中，`heapq` 默认实现的是 **小根堆**（堆顶始终是最小值）。

- **入堆**：`heapq.heappush(heap, item)` -> $O(\log N)$
- **出堆**：`heapq.heappop(heap)` -> $O(\log N)$
- **大根堆技巧**：将数值取负数存入，弹出后再取负数转回来。

------

## 1. 【淘天】周赛刷分（动态维护最值）

### 题目分析

每次比赛都要用**分数最低**的账号，且每次赛后需要知道**所有账号的最大值**。

- **痛点**：账号分数在动态变化，普通的 `min()` 和 `max()` 都是 $O(N)$，会超时。
- **解法**：使用**小根堆**维护账号分数。用一个变量 `max_score` 记录全局最大值。

### 核心代码

```python
import heapq

# n: 账号数, m: 比赛数
n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

heap = []
current_max = 0

# 1. 建立初始小根堆，并找出初始最大值
for score in a:
    heapq.heappush(heap, score)
    current_max = max(current_max, score)

# 2. 模拟 m 次比赛
for i in range(m):
    # 弹出分数最低的账号
    min_score = heapq.heappop(heap)
    # 参加比赛后分数增加 b[i]
    new_score = min_score + b[i]
    
    # 动态更新全局最大值
    current_max = max(current_max, new_score)
    
    # 将新分数放回堆中
    heapq.heappush(heap, new_score)
    print(current_max)
```

------

## 2. 【饿了么】礼物分配顺序（元组堆排序）

### 题目分析

模拟排队领取礼物。如果没领够，就去队尾重新排。

- **关键数学转换**：不需要真实模拟队列进出。一个孩子需要领礼物的总次数（轮次）等于 $\lceil Q_i / m \rceil$。
- **排序规则**：
  1. 轮次越小的孩子越早离开。
  2. 轮次相同的，初始编号越小的越早离开。
- **解法**：利用 `heapq` 存储元组 `(轮次, 编号)`。Python 元组比较时，若第一位相同则比第二位，完美契合需求。

### 核心代码

Python

```python
import heapq

n = int(input())
m = int(input())
q = list(map(int, input().split()))

heap = []
for i in range(n):
    # 向上取整公式：(a + b - 1) // b
    # 计算该孩子需要领多少轮
    rounds = (q[i] + m - 1) // m 
    # 存入元组：(轮次, 编号)
    # 编号从1开始，所以是 i + 1
    heapq.heappush(heap, (rounds, i + 1)) 
    
# 堆弹出顺序即为离开顺序
res = []
while heap:
    # heappop 返回 (rounds, id)，我们只需要 id
    res.append(str(heapq.heappop(heap)[1]))

print(" ".join(res))
```

------

## 3. 【竹子】最小操作次数（大根堆与贪心）

### 题目分析

每次把最长的竹子砍掉一半，求所有竹子等高的最少操作数。

- **贪心策略**：要让大家等高，必须把“出头鸟”砍下来。每次只处理当前**最长**的竹子。
- **解法**：使用**大根堆**（存负数）。同时维护一个全局最小值 `min_v`，作为目标高度。这个最小值是可能变化的 比如【3，5】 2整除5的得到的是2要把min_v更新为2  把2推进去 然后3//2=1之后再更新为1 1推进去 最后再2//2=1 结束 count=3
- **Break 条件**：当堆顶最大值已经等于最小值时，说明所有竹子已等高。

### 核心代码



```python
import heapq

n = int(input())
l = list(map(int, input().split()))

# 1. 建立大根堆
heap = []
min_v = float('inf') # 记录当前全场最小值

for x in l:
    heapq.heappush(heap, -x) # 存入负数模拟大根堆
    if x < min_v:
        min_v = x

res = 0
while heap:
    # 2. 弹出当前最高的竹子
    t = -heapq.heappop(heap)
    
    # 3. 关键判定：如果最高等于最低，说明已经全部齐平
    if t == min_v:
        break
        
    # 4. 砍一刀：向下取整
    t //= 2
    res += 1
    
    # 5. 更新全局最小值（因为砍完后的竹子可能比之前的最小值还小）
    if t < min_v:
        min_v = t
        
    # 6. 放回堆中继续下一轮贪心
    heapq.heappush(heap, -t)

print(res)
```



------

## 💡 总结与启发

1. **什么时候用堆？**
   - 需要频繁获取最值（最大或最小）。
   - 数据在不断变化（动态更新）。
2. **向上取整公式**：`(a + b - 1) // b` 是笔试必备技巧，避免浮点数精度问题。
3. **元组入堆**：当你需要按照“第一关键字、第二关键字”排序时，直接存元组 `(key1, key2)` 进堆非常高效。

------

**这份笔记整理得还可以吗？如果你需要我针对某道题画一个逻辑流程图（Flowchart），可以告诉我！**