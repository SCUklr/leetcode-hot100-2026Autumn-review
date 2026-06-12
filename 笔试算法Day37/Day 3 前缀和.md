# Day3 前缀和

前缀和算法，是用来快速求解数组中某一个区间的区间和的值，如果对于每一个询问，都可以在$$O(1$$的时间复杂度内快速求解，如果使用枚举的思想，则平均复杂度为$$O(n$$，远高于$$O(1$$的复杂度，那么前缀和是如何做到这一点的，其实是通过区间拆分+预处理的思想得到的，预处理的复杂度为$$O(n$$

**算法步骤**

对于给定的一个数组，如下图所示，其中，0~8为数组的下标

![img](https://my.feishu.cn/space/api/box/stream/download/asynccode/?code=NTg5ZDA5NTU5ZTczYjgxYTI5ZmZmNDdmYTg5YWU0NmNfTlFwdFd1Wm1iTkMxbWJuMHR2MnQwSU1INWtpSXNUa0pfVG9rZW46SkZUWWJoemJYb3V1YnF4dHdFbmNCdmhsbndEXzE3Njc5NjczODc6MTc2Nzk3MDk4N19WNA)

那么，对于数组任意的一个区间范围$$[i,j$$，如何快速地求解它的区间和？

首先，我们可以看几个例子

$$[0,2$$的区间和为$$w[0]+w[1]+w[2]=1+2+4=$$

$$[1,3$$的区间和为$$w[1]+w[2]+w[3]=2+4+5=1$$

我们可以预处理一个前缀和数组$$$$，其中$$s[i$$表示区间$$[0,i$$的区间和，那么我们很容易得出$$s[i$$的递推式

$$s[i]=s[i-1]+w[i],s[0]=w[0$$

根据上述式子，我们可以得到一个前缀和数组，如下图所示

![img](https://my.feishu.cn/space/api/box/stream/download/asynccode/?code=ODQyNjVhODk5OGM2YTRhZjJiOTkwYTc3OTQxNDk0MjhfNkp1WnpYWmlQRXZOQXBtS2JUdHdCM0s5dWw2TXo1eURfVG9rZW46S3FOUmJxUlNSb2ZQYWZ4aGppWmNyRXRtbjlSXzE3Njc5NjczODc6MTc2Nzk3MDk4N19WNA)

我们知道，对于区间$$[0,i$$的前缀和为$$s[i$$，区间$$[0,j$$的前缀和为$$s[j$$，则区间$$[j,i$$的前缀和为$$s[i]-s[j-1$$，具体计算方式如下：

$$[j:i]区间和=w[i]+w[i+1]+...w[j]$$

$$s[i]=w[0]+w[1]+...w[i]$$

$$s[j-1]=w[0]+w[1]+...+w[j-1]$$

$$[j:i]区间和=s[i]-s[j-1]$$

因此，我们只需要预处理出前缀和数组，就可以根据上述计算公式，快速地计算出任意一个区间的区间和，在实际笔试或者面试中，**为了减少边界情况的考虑，我们更习惯性地将数组下标设置为从1开始**。

**使用场景**

- **一维前缀和**主要是用于**快速地求解某一个区间和**，但是前缀和是**静态的算法**，就是说这个数组中每一个元素的值不能被修改，如果要一边修改一边动态查询，就需要使用**树状数组**或者**线段树**这种数据结构来实现动态查询。
- 二维前缀和**主要是针对二维场景**，比如对于一个矩阵，矩阵的长度为$$$$，宽度为$$$$，它对应有$$n*$$个整数点，每一个点对应的权值不同，使用二维前缀和可以快速求出起点为$$(x1,y1$$，终点为$$(x2,y2$$的小矩形的权值和。

## 1.区间和



## 2.三倍和问题：每个数通过求10的余数 算出各位 然后整除十算出十位的数以此类推算出数位和

``` python
def digit_sum(x):
    s = 0
    while x != 0:
        s += x % 10
        x //= 10
    return s
```

````Python
length, ask = map(int, input().split())
l = [0] + list(map(int, input().split()))
# 预处理各位数字之和
def digit_sum(x):
    s = 0
    while x != 0:
        s += x % 10
        x //= 10
    return s
# 计算前缀和
s = [0] * (length + 1)
for i in range(1, length + 1):
    s[i] = s[i - 1] + digit_sum(l[i])

for _ in range(ask):
    left, right = map(int, input().split())
    sum = s[right] - s[left - 1]
    if sum % 3 == 0:
        print("YES")
    else:
        print("NO")
````



## 3.矩阵前缀和

### 二维前缀和是什么？

定义一个数组 pre[x][y] 表示： **从矩阵左上角 (1,1) 到 (x,y) 这个子矩阵的所有元素之和**

也就是：

text

```
pre[x][y] = 矩阵[1..x][1..y] 的所有数之和
```

### 如何计算 pre[][]？（递推公式）

Python

```
pre[i][j] = pre[i-1][j] + pre[i][j-1] - pre[i-1][j-1] + a[i][j]
```

（画个图就懂了：大矩形 = 上方 + 左方 - 左上方重叠部分 + 当前格子）

### 如何用 pre 求任意子矩阵 [x1..x2][y1..y2] 的和？

公式（超级重要，背下来）：

text

```
sum = pre[x2][y2] - pre[x1-1][y2] - pre[x2][y1-1] + pre[x1-1][y1-1]
```

（减掉多算的部分，再把被减两次的左上角加回来）

### 标准代码模板（Python）

```python
# 读输入
n, m, q = map(int, input().split())

# 矩阵下标从1开始（最方便）
a = [[0] * (m+1) for _ in range(n+1)]         # a[1..n][1..m]
pre = [[0] * (m+1) for _ in range(n+1)]       # 前缀和

# 读矩阵
for i in range(1, n+1):
    row = list(map(int, input().split()))
    for j in range(1, m+1):
        a[i][j] = row[j-1]

# 建二维前缀和
for i in range(1, n+1):
    for j in range(1, m+1):
        pre[i][j] = pre[i-1][j] + pre[i][j-1] - pre[i-1][j-1] + a[i][j]

# 回答 q 次询问
for _ in range(q):
    x1, y1, x2, y2 = map(int, input().split())
    ans = pre[x2][y2] - pre[x1-1][y2] - pre[x2][y1-1] + pre[x1-1][y1-1]
    print(ans)
```



## 4.抓捕犯人--二维前缀和+1

```python
# 输入 n, A, B 的值
n, A, B = map(int, input().split())
s = [[0] * (1001) for _ in range(1001)]
a = [[0] * (1001) for _ in range(1001)]
def query(x1, y1, x2, y2):
    return s[x2][y2] - s[x2][y1 - 1] - s[x1 - 1][y2] + s[x1 - 1][y1 - 1]
# 读取 n 对坐标 (x, y) 并记录到数组 a 中
for _ in range(n):
    x, y = map(int, input().split())
    a[x][y] += 1

# 计算前缀和数组 s
for i in range(1, 1001):
    for j in range(1, 1001):
        s[i][j] = s[i][j - 1] + s[i - 1][j] - s[i - 1][j - 1] + a[i][j]

res = 0

# 遍历所有可能的左上角 (x1, y1)，计算每个子矩形的和，并更新最大值 res
for x1 in range(1, 1001):
    for y1 in range(1, 1001):
        x2 = min(x1 + A ,1000)
        y2 = min(y1 + B , 1000)
        res = max(res, query(x1, y1, x2, y2))

# 输出结果
print(res)
```

