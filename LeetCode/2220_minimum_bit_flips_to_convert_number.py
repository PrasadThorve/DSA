"""
Link : https://leetcode.com/problems/minimum-bit-flips-to-convert-number/description/
"""

#Complexity Analysis 
#time : Best : O(k) where k is number of set bits in start^goal
        # worst : O(log n) where n = max(star, goal)
#space : O(1)

#solution 
class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:

        ans = start ^ goal
        count = 0
        while ans:
            ans = ans & ans-1
            count+=1

        return count