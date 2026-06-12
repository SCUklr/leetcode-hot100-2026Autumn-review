# Day 13 DFS 递归枚举

```python
# 以字符串为例 通过递归实现两条路：要么选下一个 要么不选 然后接着走
s = input()
res = []
# 一个统一模板
def dfs(pos, path):
  if pos == len(s): # 到了最后一个索引 存储字符串的如果不是空就一定是我们想要的答案之一
    if path:
      res.append(path) # 加这个答案到res
    return
  dfs(pos + 1, path)
  dfs(pos + 1, path + s[pos])
```



## 1. 字符串的子序列

**题目描述**  
给定一个字符串 s（长度 n ≤ 20，所有字符不同且小写），输出由其字符构成的**所有非空子序列**，按**字典序**递增输出，每行一个。

**样例**  
输入：`abc`  
输出：

```
a
ab
abc
ac
b
bc
c
```

**核心思路**  
每个字符有两种选择：**选 / 不选** → 总共 2ⁿ 种组合（包括空串）  
排除空串 → 2ⁿ - 1 种  
最后排序输出

### 递归版（DFS / 回溯）
```python
s = input().strip()
n = len(s)
res = []

def dfs(u: int, t: str) -> None:
    if u == n:
        if t:
            res.append(t)
        return
    dfs(u + 1, t)           # 不选
    dfs(u + 1, t + s[u])    # 选

dfs(0, "") # 从0号位索引开始
res.sort() # 按照字典序
for seq in res:
    print(seq)
```

---

## 2. 递归实现指数型枚举

**题目描述**  
从 1 ~ n 中选任意多个（**非空**），输出所有可能方案  
每行一种方案，数字升序，方案之间按字典序升序输出  
n ≤ 15

**样例**  
输入：`3`  
输出：
```
1
1 2
1 2 3
1 3
2
2 3
3
```

**核心思路**  
与上一题几乎相同，只是元素从字符变成数字 1~n  
每个数字选/不选 → 二进制位表示

### 递归版（DFS）
```python
n = int(input())
res = []

def dfs(pos: int, path: list) -> None:
    if pos == n:
        if path:
            res.append(path[:]) # 这里要注意一下整个数组都要进来
        return
    dfs(pos + 1, path)              # 不选
    dfs(pos + 1, path + [pos + 1])  # 选

dfs(0, [])
res.sort()
for seq in res:
    print(' '.join(map(str, seq)))
```

---

## 3. 猫和狗的方案数

**题目描述**  
3×3 网格，放 x 只猫、y 只狗  
同类（猫与猫、狗与狗）**不能相邻**（上下左右四连通）  
求方案数  
0 ≤ x + y ≤ 9

**样例**  
输入：`0 1` → 输出 `9`（9 个位置放 1 只狗）  
输入：`9 0` → 输出 `0`（9 只猫必然相邻）

**核心思路**  
每个格子 3 种状态：0=空、1=猫、2=狗  
总状态数 3⁹ = 19683 → 暴力枚举可行  
对每个状态：
1. 统计猫数 == x 且狗数 == y
2. 检查所有猫不相邻 + 所有狗不相邻

### Python 实现（三进制枚举）
```python
x, y = map(int, input().split())

grid = [[0] * 3 for _ in range(3)]
ans = 0

def check():
    # 与之前的三进制 check 函数完全一样
    dx = [-1, 0, 1, 0]
    dy = [0, 1, 0, -1]
    for i in range(3):
        for j in range(3):
            if grid[i][j] == 1:  # 猫
                for d in range(4):
                    ni, nj = i + dx[d], j + dy[d]
                    if 0 <= ni < 3 and 0 <= nj < 3 and grid[ni][nj] == 1:
                        return False
    for i in range(3):
        for j in range(3):
            if grid[i][j] == 2:  # 狗
                for d in range(4):
                    ni, nj = i + dx[d], j + dy[d]
                    if 0 <= ni < 3 and 0 <= nj < 3 and grid[ni][nj] == 2:
                        return False
    return True

def dfs(pos, cat_used, dog_used):
    global ans
    if pos == 9:
        if cat_used == x and dog_used == y and check():
            ans += 1
        return
    
    r, c = divmod(pos, 3)
    
    # 放空
    dfs(pos + 1, cat_used, dog_used)
    
    # 放猫
    if cat_used < x:
        grid[r][c] = 1
        dfs(pos + 1, cat_used + 1, dog_used)
        grid[r][c] = 0
    
    # 放狗
    if dog_used < y:
        grid[r][c] = 2
        dfs(pos + 1, cat_used, dog_used + 1)
        grid[r][c] = 0

dfs(0, 0, 0)
print(ans)
```

**时间复杂度**：O(9 × 3⁹) ≈ 17 万操作，瞬间过

**三进制映射**  
pos → (r = pos // 3, c = pos % 3)  
state % 3 → 当前格状态  
state //= 3 → 下一位

---

## 总结对比表

| 题目         | 枚举方式      | 复杂度  | 关键技巧                 | n/规模限制 |
| ------------ | ------------- | ------- | ------------------------ | ---------- |
| 字符串子序列 | 二进制 / 递归 | O(n×2ⁿ) | 选/不选，字符串拼接      | n ≤ 20     |
| 指数型枚举   | 二进制 / 递归 | O(n×2ⁿ) | state & (1<<i)，数字 1~n | n ≤ 15     |
| 猫和狗方案数 | 三进制枚举    | O(9×3⁹) | %3 //=3，四连通检查      | 3×3 网格   |
