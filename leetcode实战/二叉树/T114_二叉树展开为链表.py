# 给你二叉树的根结点 root ，请你将它展开为一个单链表：

# 展开后的单链表应该同样使用 TreeNode ，其中 right 子指针指向链表中下一个结点，而左子指针始终为 null 。
# 展开后的单链表应该与二叉树 先序遍历 顺序相同。
 
# 示例 1：


# 输入：root = [1,2,5,3,4,null,6]
# 输出：[1,null,2,null,3,null,4,null,5,null,6]
# 示例 2：

# 输入：root = []
# 输出：[]
# 示例 3：

# 输入：root = [0]
# 输出：[0]

class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        # 输入：根节点 root
        if not root:
            return
        # 处理
        # DFS + 递归
        self.flatten(root.left)
        self.flatten(root.right)

        right = node.right # 暂存右子树
        root.right = node.left
        root.left = None # 左子树全部打成空

        temp = root
        while temp.right:
            temp = temp.right # 不断右移直到最右边节点
        temp.right = right # 将之前暂存的右子树接上去
        # 输出: 无需输出
        return 
