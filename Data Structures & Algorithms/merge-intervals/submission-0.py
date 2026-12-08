class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        #1 3 , 1 5, 2 6

        # sort by start times

        # save a start and end time 
        # set start to current interval start
        # set end to current interval end
        # move to next interval
        # if the next interval start time is less than current end time
        # set current ent time to max of 2 intervals end times
        # if the current intervals start time is more
        # save the current start and end as a interval in results
        # reset start and end to current intervals start and end 
        
        if intervals == []:
            return []
        
        intervals.sort()

        merged_intervals = []

        start = intervals[0][0]
        end = intervals[0][1]

        for n_start, n_end in intervals[1:]:

            if n_start <= end:
                end = max(n_end, end)
            else:
                merged_intervals.append([start, end])
                start = n_start
                end = n_end
        merged_intervals.append([start, end])

        return merged_intervals
