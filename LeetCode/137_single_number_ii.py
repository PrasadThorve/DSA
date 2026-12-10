"""
Link : https://leetcode.com/problems/single-number-ii/

#Complexity
Approach 1 (Hash Map)          -> Time : O(n)        Space : O(n)
Approach 2 (Bit Manipulation)  -> Time : O(32 * n)   Space : O(1)
Approach 3 (Sorting)           -> Time : O(n log n)  Space : O(n) (Python's sort uses extra memory)
Approach 4 (ones / twos)       -> Time : O(n)        Space : O(1)   <- optimal, single pass
"""


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        #approach 1 : Using hash Map
        # Time : O(n), Space : O(n)
        # hashCount = {}
        # for item in nums:
        #     hashCount[item] = hashCount.get(item, 0) + 1

        # for key, val in hashCount.items():
        #     if val == 1 :
        #         return key


        # approach 2 : Using Bit Manipulation
        # Time : O(32 * n) = O(n), Space : O(1)
        # count of 1s at each bit position % 3 gives the bit of the single number
        # ans = 0
        # for bitIndex in range(32):
        #     cnt = 0
        #     for item in nums:
        #         if item & (1<<bitIndex):
        #             cnt+=1
        #     if cnt%3==1:
        #         ans = ans | (1<<bitIndex)

        # # Python ints are not 32-bit, so convert back if bit 31 (sign bit) is set
        # if ans & (1<<31):
        #     ans -= 1<<32

        # return ans


        #approach 3 : sorting
        # Time : O(n log n), Space : O(n)
        # nums.sort()
        # for i in range(len(nums)):
        #     if len(nums)==1:
        #         return nums[i]
        #     elif i==0 and nums[i]!=nums[i+1]:
        #         return nums[i]
        #     elif i==len(nums)-2 and nums[i]!=nums[i+1]:
        #         return nums[i+1]
        #     elif (nums[i] != nums[i+1] and nums[i] != nums[i-1]):
        #         return nums[i]


        #approach 4 : concept of bucket
        # Time : O(n), Space : O(1)
        # ones = bits seen once, twos = bits seen twice (mod 3 counter for every bit)
        ones = 0
        twos = 0
        for item in nums:
            ones = (ones^item) & ~twos
            twos = (twos^item) & ~ones

        return ones
