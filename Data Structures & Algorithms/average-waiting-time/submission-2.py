class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        
        timesAdded = 0
        avg = len(customers)
        waiting = 0
        for arrival, t in customers:
            waiting = max(arrival,waiting) + t
            timesAdded += waiting - arrival
        
        return timesAdded/ avg









