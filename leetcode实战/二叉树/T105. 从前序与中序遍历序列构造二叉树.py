# 给定两个整数数组 preorder 和 inorder ，其中 preorder 是二叉树的先序遍历， inorder 是同一棵树的中序遍历，
# 请构造二叉树并返回其根节点。

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # 输入：两个数组 先序遍历和中序遍历（中左右和左中右）
        # 处理：递归
        # 递归刹车片
        if not preorder or not inorder:
            return None
        # 前序的第一个节点就是根节点，根据这个根节点的index，使用中序划分左右子树，继续递归
        root = TreeNode(preorder[0])
        mid = inorder.idx(preorder[0])

        root.left = self.buildTree(preorder[1:1+mid], inorder[0:mid])
        root.right = self.buildTree(preorder[mid+1:], inorder[mid+1:])
        # 输出：构造完成后的二叉树根节点
        return root


        