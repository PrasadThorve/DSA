"""
Link : https://leetcode.com/problems/lemonade-change/

#Complexity
Time : O(n)   # one pass over the bills
Space : O(1)  # the change dict always has just 3 keys

#Idea (Greedy)
For a $20 bill, give $10 + $5 first if possible, and use three $5 only if not.
$5 bills are more useful (they're needed for both $10 and $20 customers),
so keep as many of them as possible.
"""


class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        change = {5:0, 10:0, 20:0}
        for bill in bills:
            if bill==5:
                change[5] += 1

            elif bill==10:
                change[10]+=1
                if change[5]>=1:
                    change[5]-=1
                else:
                    return False

            elif bill==20:
                change[20]+=1
                if change[10]>=1 and change[5]>=1:
                    change[10]-=1
                    change[5]-=1
                elif change[5]>=3:
                    change[5]-=3
                else:
                    return False

        return True
