# Day 8 二分结果

## 分糖果

n人 A类糖果a个 B类糖果b个 每个人只能拿一种 问得到糖最少的那位最多能拿多少糖果？



```python
n, a, b = map(int, input().split())
l, r = 1, (a + b) // n

while l < r:
    m = (l + r + 1) // 2 # 上取中点
    if a // m + b // m >= n:
        l = m
    else:
        r = m - 1
print(l)
# 因为每个人能拿到的最少糖果数一定在 1 到 (a+b)/n 之间，
# 我在这个区间里取一个中点 x，
# 判断如果要求每个人至少拿 x 个糖，
# 用 a//x + b//x 能不能凑出 n 个人。
# 如果可以，说明答案至少是 x，向右找；
# 如果不可以，说明 x 太大，向左缩。
```



## 购物系统的降级策略

给定数组 `R[ ]` 和整数 `cnt`。
 若 `sum(R) ≤ cnt`，输出 `-1`。
 否则设定阈值 `v (v ≥ 0)`，将每个元素裁剪为 `min(R[i], v)`，
 记 `S(v) = sum(min(R[i], v))`。
 求最大的 `v`，使 `S(v) ≤ cnt`。



**善于使用 sum() min() max() 可以显著提升你用 Python 写算法题的速度和能力！！！**

```python
arr = list(map(int, input().split()))
cnt = int(input())
# 善于使用sum() max() min()能显著提升你用 Python 写算法题的速度！！！
if sum(arr) <= cnt:
    print(-1)
else:
    l, r = 0, max(arr)
    while l < r:
        m = (l + r + 1) // 2
        s = 0 # 存储总和
        for x in arr:
            s += x if x <= m else m # 这么写就不需要分别算出来小于阈值的数的和，以及大于阈值的数的数量乘以阈值 直接用累加来算
        if s > cnt:
            r = m - 1
        else:
            l = m
    print(l)
        



```

## 通关游戏

最折腾的一个 主要是首先要理顺无论血量是加还是减少本质上都是二倍血量-当前boss值

```python
n = int(input()) # 关卡数
arr = list(map(int, input().split())) # 存储每关卡的血量
maxv = max(arr)

l, r = 1, maxv
while l < r:
    mid = (l + r) // 2 # 左边界
    cur = mid
    ok = True
    for num in arr:
        # cur 本质上是 cur = 2 * cur - num
        cur = 2 * cur - num
        if cur < 0:
            ok = False
            break # 出现一次就可以直接跳出循环了
    if ok:
        r = mid
    else:
        l = mid + 1
print(l)
```

