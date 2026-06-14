# T79 单词搜索 
# 给定一个 m x n 二维字符网格 board 和一个字符串单词 word 。如果 word 存在于网格中，返回 true ；否则，返回 false 。

# 单词必须按照字母顺序，通过相邻的单元格内的字母构成，其中“相邻”单元格是那些水平相邻或垂直相邻的单元格。同一个单元格内的字母不允许被重复使用。

# 输入：board = [['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], word = "ABCCED"
# 输出：true

from typing import List

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # 输入：二维数组、目标 word str
        m, n = len(board), len(board[0]) # 行和列
        # 算法处理
        # i, j, k 分别对应 board 的横坐标、纵坐标和 word 的对应位置
        def dfs(i: int, j: int, k: int) -> bool: 
            # 退出条件
            if k == len(word):
                return True
            # 边界值
            if i < 0 or i >= m or j < 0 or j >= n or board[i][j] != word[k]:
                return False

            # 开始递归 剪枝 回退
            tmp = board[i][j]
            board[i][j] = '#' # 当前经过的这格直接赋值非字符防止之后重新回到这个格子

            # 递归
            if (dfs(i + 1, j, k + 1) 
            or dfs(i - 1, j, k + 1)
            or dfs(i, j + 1, k + 1)
            or dfs(i, j - 1, k + 1)):
                return True

            # 回归原值
            board[i][j] = tmp
            return False


        # 输出布尔值
        for i in range(m):
            for j in range(n):
                if dfs(i, j, 0):
                    return True

        # 默认False
        return False
        
if __name__ == "__main__":
    board1 = [
        ['A', 'B', 'C', 'E'],
        ['S', 'F', 'C', 'S'],
        ['A', 'D', 'E', 'E']
    ]
    word1 = "ABCCED"
    print(Solution().exist(board1, word1))
