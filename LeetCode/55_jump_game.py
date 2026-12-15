"""
Link : https://leetcode.com/problems/jump-game/

#Complexity
Time : O(n)   # one pass over the array
Space : O(1)  # only maxIndex is stored

#Idea (Greedy)
Track the farthest index reachable so far (maxIndex).
You get stuck only at an index with value 0 where maxIndex stops at that index.
If that index is not the last one, the end can't be reached.
"""


class Solution:
    def canJump(self, nums: list[int]) -> bool:

        maxIndex = 0
        for i in range(len(nums)):
            val = nums[i]
            maxIndex = max(val+i, maxIndex)
            if val == 0 and maxIndex==i and maxIndex<len(nums)-1:
                return False


        return True
