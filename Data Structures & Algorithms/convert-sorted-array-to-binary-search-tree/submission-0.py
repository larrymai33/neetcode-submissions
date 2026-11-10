class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        i = 0
        def build(lo, hi):
            nonlocal i
            if lo > hi: return None
            mid = (lo + hi) // 2
            left = build(lo, mid - 1)
            node = TreeNode(nums[i]); i += 1   # visit root in the middle
            node.left = left
            node.right = build(mid + 1, hi)
            return node
        return build(0, len(nums) - 1)

        
