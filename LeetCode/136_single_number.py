"""
Link : https://leetcode.com/problems/single-number/

#Complexity
Time : O(n)   # one pass over the array
Space : O(1)  # only one variable

#Idea
x ^ x = 0 and x ^ 0 = x, so XOR of all elements cancels every pair
and leaves only the number that appears once.
"""


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        x = 0
        for item in nums:
            x ^= item
        return x
