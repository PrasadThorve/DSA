"""
Link : https://leetcode.com/problems/assign-cookies/

#Complexity
Time : O(n log n + m log m)   # sorting g (n children) and s (m cookies); the two-pointer loop is O(n + m)
Space : O(1) extra             # only pointers (Python's sort itself can use up to O(n + m) temporary memory)

#Idea (Greedy)
Sort both lists. Give the smallest cookie that is big enough to the least greedy child.
If the current cookie is too small for the current child, it is too small for every
later child too, so skip that cookie.
"""


class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        output = 0
        g.sort()
        s.sort()
        i = 0
        j = 0
        ans = 0
        while(i<len(g) and j<len(s)):
            if(s[j]>=g[i]):
                j+=1
                i+=1
                ans+=1
            elif[s[j]<g[i]]:
                j+=1

            else:
                i+=1

        return ans
