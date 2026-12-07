"""
Link : https://leetcode.com/problems/number-of-1-bits/

#Complexity
Time : O(log n)   # loops over every bit of n
Space : O(log n)  # binary string of n
"""


class Solution:
    def hammingWeight(self, n: int) -> int:

        val = bin(n)[2:]
        # print(val)
        val = str(val)
        # print(type(val))
        count = 0
        for char in val:
            if char=='1':
                count+=1

        return count
