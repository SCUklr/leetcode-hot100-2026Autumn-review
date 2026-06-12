# Day 2 哈希表

------

### 📝 Python 哈希表 ACM 模式笔试笔记

#### 一、 Python 哈希语法（快速参考）

1. **去重 (set)**：`siz = len(set(arr))` $\rightarrow$ $O(n)$ 时间内得到不重复元素的个数。
2. **计数 (dict/Counter)**：
   - `cnt = {}` $\rightarrow$ `cnt[x] = cnt.get(x, 0) + 1` （基础写法）。
   - `from collections import Counter` $\rightarrow$ `cnt = Counter(arr)` （进阶写法，更安全且快）。
3. **字符串拼接**：`res = []; res.append("you"); print("".join(res))` （**必须**这么写，否则 $10^5$ 数据必超时）。

------

#### 二、 ACM 模式须知：如何读数据最快？

在 $10^5$ 级别的数据量下，Python 选手请统一使用这种读法：

Python

```
import sys

# 一次性读取整个文件并按空格/换行切开，得到一个字符串列表
data = sys.stdin.read().split()

# 接下来按顺序从 data 里拿值
# n = int(data[0])
# k = int(data[1])
# arr = data[2:]
```

------

#### 三、 重点题目纯逻辑实现

##### 1. 数组的最大权值 (去重 + 贪心)

**题目核心**：不管 $k$ 是多少，你最多只能选出“原数组中不同数字总数”那么多种数字。

Python

```python
n, k = map(int, input().split())
s = set(list(map(int, input().split())))
print(min(k, len(s)))
```

##### 2. 史莱姆大军 (哈希表模拟)

**题目核心**：每一秒都是一次新的“占领”，需要统计每秒有多少个**独一无二**的坐标在范围内。

Python

```python
n = int(input())
a = [0] + list(map(int, input().split()))
pos = [i for i in range(n + 1)]

for _ in range(1, n + 1):
  st = set()
  for i in range(1, n + 1):
    if a[i] == 1:
      pos[i] += 1
    else:
      pos[i] -= 1
    if 1 <= pos[i] <= n:
      st.add(pos[i])
  print(n - len(st), end = ' ')
```

##### 3. 颜色配对 (哈希计数)

题目核心：计算有多少对 $(男, 女)$ 颜色不同。

公式：$结果 = \sum (女生总数 - 与当前男生颜色相同的女生数)$。

Python

```python
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

# 谁跟我撞色了？
girl_cnt = {}
for color in b:
    girl_cnt[color] = girl_cnt.get(color, 0) + 1
# 遍历每个男生
res = 0
for color in a:
    res += (n - girl_cnt.get(color, 0))
print(res)
```

------

### 💡 避坑总结

1. **读数据**：用 `sys.stdin.read().split()`。
2. **去重**：用 `len(set(...))`。
3. **统计**：用 `Counter`。
4. **打印**：用 `" ".join(list)` 解决多个数字空格分隔的问题。
5. **类型**：`data` 读进来全是字符串，涉及加减法一定要 `int()` 转换。

希望这套笔记能帮你稳稳拿下 Python 笔试！如果有哪行逻辑不清楚，随时问我。