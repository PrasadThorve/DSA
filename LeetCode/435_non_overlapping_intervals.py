"""
Link : https://leetcode.com/problems/non-overlapping-intervals/

#Complexity
Time : O(n log n)   # sorting by end time; the loop itself is O(n)
Space : O(1) extra  # only prev and a counter (Python's sort can use up to O(n) temporary memory)

#Idea (Greedy)
Sort intervals by their end time. Always keep the interval that ends earliest,
because it leaves the most room for the rest. If the next interval starts before
the kept one ends, it overlaps, so remove it (count it) and keep the earlier-ending one.
"""


class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:

        intervals.sort(key=lambda x:x[1])
        remove = 0
        prev = intervals[0]
        for i in range(1, len(intervals)):
            curr = intervals[i]
            if prev[1] > curr[0]:
                remove +=1
            else:
                prev = curr




        return remove
