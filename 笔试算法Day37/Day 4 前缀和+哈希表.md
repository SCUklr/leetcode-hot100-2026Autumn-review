# Day 4 前缀和+哈希表

## [和为K的子数组](https://www.neituiya.com/oj/3/961)

## 题目描述

给定一个长度为n*n*数组a1,a2,...,an*a*1,*a*2,...,*a**n*和一个整数k*k*，请你计算数组中区间和为k*k*的子数组个数。

注意：子数组中的元素在数组中位置是连续的。例如al,al+1,...ar*a**l*,*a**l*+1,...*a**r*

## 输入描述

第一行输入两个正整数n*(1≤*n*≤105)和*k*(−109≤*k*≤109)

第二行输入*n*个正整数ai(−104≤ai≤104)，用来表示数组

## 输出描述

输出一个整数，表示最长满足题目条件的长度。

## 样例

**输入**

```text
5 2
-1 -2 1 2 3
```

**输出**

```text
1
```

想一下**LeetcodeT1:两数之和**是怎么做的

```python
n, k = map(int, input().split())
l = [0] + list(map(int, input().split()))
cnts = {0: 1}
total = 0
res = 0
for i in range(1, n + 1):
  total += a[i]
  if total - k in cnts:
    res += cnts[total - k]
  cnts[total] = cnts.get(total, 0) + 1
print(res)
```



## [K倍区间](https://www.neituiya.com/oj/3/321)

乘法变成求模

```python
N, K = map(int, input().split())
L = [0] * (N + 1)
for i in range(1, N + 1):
    L[i] = int(input())
# 乘法变成求模的加法
res = 0
total = 0
cnts = {0: 1}
for i in range(1, N + 1):
    total = (total + L[i]) % K
    if total in cnts:
        res += cnts[total] # 如果你发现这个余数已经被记录在案了 就说明从这个余数第一次出现到现在这次出现 这之间是存在可以整除的区间的 之所以+= cnts[total]是因为比如第一次碰到就说明和的同余数出现了两次 那你当前位置往前就存在一种可能你这里的前缀和减去之前那一个前缀和就能整除K 同理继续碰到一次就是你这里的前缀和减去前面两种前缀和的两种可能
    cnts[total] = cnts.get(total, 0) + 1
print(res) 
```



## [魔法师](https://www.neituiya.com/oj/3/9)

直接把负数变成1正数变成0,乘法变加法

total = n*(n+1)/2

```python
n = int(input())
arr = [0] + [1 if x < 0 else 0 for x in map(int, input().split())]

total = n * (n + 1) // 2
cnts = {0: 1}
white = 0
s = 0

for i in range(1, n+1):
    s = (s + arr[i]) % 2
    white += cnts.get(s, 0)
    cnts[s] = cnts.get(s, 0) + 1

print(total - white, white)
```

