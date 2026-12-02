class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        

        ans = 0
        x = len(customers)

        prev = 0
        for i in customers:
            chosen = max(i[0], prev)
            prev = chosen + i[1]
            ans += (prev - i[0])
        return ans / x
