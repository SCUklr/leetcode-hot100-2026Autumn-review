# Day 22: 线性DP + 双指针

## 1. 前置知识

### 线性动态规划 (Linear DP)

线性 DP 通常用于解决数组或序列中的最值问题。核心思想是将大问题分解为子问题，通过状态转移方程递推求解。

- **常见定义**：`dp[i]` 通常表示“以第 `i` 个元素结尾的...（最长长度、最大和、最大高度等）”。
- **时间复杂度**：通常为 $O(N^2)$，部分可优化至 $O(N \log N)$。

### 双指针与子数组 (Two Pointers & Subarray)

- **应用场景**：处理连续区间（Subarray）问题。
- **配合 DP**：常用于限制 DP 的作用范围（例如本期的“最大数组和”，仅在全是偶数的区间内进行 DP）。
- **Kadane 算法**：用于求最大/最小子数组和，状态转移方程为 `dp[i] = max(nums[i], dp[i-1] + nums[i])`。

------

## 2. 代码模板

### 模板一：最长递增子序列 (LIS) - $O(N^2)$



```python
# 适用于：求最长子序列长度、堆箱子、最大权值链
n = len(nums)
dp = [1] * n  # 或根据题目初始化为权重

for i in range(n):
    for j in range(i):
        if nums[j] < nums[i]:  # 满足递增条件
            dp[i] = max(dp[i], dp[j] + 1) # 或 + nums[i]
res = max(dp)
```

### 模板二：区间内的 Kadane 算法

Python

```python
# 适用于：在特定条件下（如全是偶数）求子数组的最值
i = 0
while i < n:
    if not check(nums[i]): # 不满足条件，跳过
        i += 1
        continue
    
    j = i
    current_dp = 0
    while j < n and check(nums[j]):
        # 在 [i, j] 区间内做 DP
        current_dp = min(nums[j], current_dp + nums[j]) # 求最小子数组和示例
        update_result(current_dp)
        j += 1
    i = j # 移动左指针到下一段
```

------

## 3. 题目解析

### 题目一：最大数组和 (ak机与偶数区间)

**标签**：`Middle` `DP` `双指针` `Kadane算法`

#### 题目描述

给定一个数组，可以进行**最多一次**操作：选择一个元素**全是偶数**的区间，使这个区间所有元素除以 2。求最终所有元素之和的最大值。

#### 解题思路

1. **转化问题**：总和 `Total` 是固定的。要让最终和最大，就是让操作带来的“损失”最小，或者带来的“收益”最大。
   - 变化量 = `新区间和` - `旧区间和` = `(Sum / 2)` - `Sum` = `- (Sum / 2)`。
   - 要让最终结果最大，即求 `Total - (Subarray_Sum / 2)` 的最大值。
   - 等价于求 **全是偶数的连续子数组中，和最小的那个**（Min Subarray Sum）。
2. **双指针划定范围**：利用 `i` 和 `j` 指针找到原数组中一个个“全是偶数”的连续片段。
3. **区间内 DP**：在每个偶数片段内，使用 Kadane 算法求最小子数组和。

#### 代码实现



```Python
# 最大数组和
# DP + 双指针
n = int(input())
a = [0] + list(map(int, input().split()))
dp = [0] * (n + 1) # 以第i个数字结尾的最大值 也就是你要找的全为偶数的子区间的最小值
total = 0
for num in a:
  total += num
res = total
# 左指针 i, 右指针 j
i = 1
while i <= n:
  # 左指针必须为偶数 否则跳过
  if a[i] % 2 != 0:
    i += 1
    continue
  # 右指针 j 创建
  j = i
  while j <= n and a[j] % 2 == 0:
    j += 1 # 找到最右边 使得 i, j 之间全是偶数
  # 现在开始状态转移
  for k in range(i, j):
    dp[k] = min(0, dp[k - 1]) + a[k] # 尽可能
    res = max(res, total - (dp[k] // 2))
  i = j # 移动左指针
print(res)
```

------

### 题目二：最长递增子序列 (LeetCode 300)

**标签**：`Easy/Middle` `基础DP`

#### 题目描述

给你一个整数数组 `nums`，找到其中最长严格递增子序列的长度。

例如：`[10, 9, 2, 5, 3, 7, 101, 18]` -> 最长为 `[2, 3, 7, 101]`，长度 4。

#### 解题思路

经典的 $O(N^2)$ 动态规划。

1. **定义**：`dp[i]` 表示以 `nums[i]` **结尾**的最长递增子序列的长度。
2. **初始化**：每个元素自身构成长度为 1 的子序列，故 `dp` 全为 1。
3. **转移**：对于每个 `i`，遍历它前面的所有 `j` (`0` 到 `i-1`)。如果 `nums[j] < nums[i]`，说明 `i` 可以接在 `j` 后面，尝试更新 `dp[i]`。
4. **注意**：本题不需要开头补 0，直接处理即可。

#### 代码实现



```Python
# 最长递增子序列 求长度
nums = list(map(int, input().split())) # 这里不需要开头放0 求的本来就是个长度
n = len(nums)
dp = [1] * (n + 1)
res = 0

# 这里j i为左右指针
for i in range(n):
  for j in range(i):
    if nums[j] < nums[i]:
      dp[i] = max(dp[i], dp[j] + 1)
  res = max(res, dp[i])

print(res)
```

------

### 题目三：华为圣诞礼盒 (堆箱子)

**标签**：`Middle` `LIS变种` `排序`

#### 题目描述

给定 `n` 个礼盒，每个礼盒有长、宽、高。要求堆出的箱子下面的长、宽、高必须**严格大于**上面的盒子。求能堆出的最大高度（所有盒子高度之和）。

#### 解题思路

这是 LIS 问题的二维/三维加权版。

1. **排序（核心）**：因为输入是乱序的，而物体堆叠有物理限制（小的在上，大的在下）。必须先对盒子排序（按长、宽、高升序），将物理依赖转化为数组的前后依赖。
2. **定义 DP**：`dp[i]` 表示以第 `i` 个盒子为**底座**时，能堆出的最大高度。
3. **初始化**：`dp[i]` 至少等于该盒子自己的高度。
4. **转移**：遍历 `i` 之前的所有 `j`，如果 `box[j]` 的三个维度都严格小于 `box[i]`，则 `dp[i] = max(dp[i], dp[j] + box[i].height)`。

#### 代码实现

```python
# 【华为堆礼盒】
n = int(input())
ls = []
for _ in range(n):
  l, w, h = map(int, input().split())
  ls.append([l, w, h])
ls.sort() # 这里不用在意先后顺序 大大方方用sort()

dp = [box[-1] for box in ls] # 这里的初始状态是每个盒子自己的高度

# 依旧双指针
for r in range(n):
  for l in range(r):
    if(ls[l][0] < ls[r][0] and ls[l][1] < ls[r][1] and ls[l][2] < ls[r][2]):
      dp[r] = max(dp[r], dp[l] + ls[r][2])

print(max(dp))
```