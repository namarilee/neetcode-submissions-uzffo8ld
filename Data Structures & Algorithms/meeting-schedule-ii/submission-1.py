"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        time = [] #[start, 1] or [end, -1]
        
        for i in intervals:
            time.append([i.start, 1])
            time.append([i.end, -1])
        
        time.sort()

        rooms = count = 0
        #what is the maximum number of meetings happening at the same time?
        for t in time:
            count += t[1] #add 1 if start, subtract 1 if end
            rooms = max(rooms, count)
        
        return rooms