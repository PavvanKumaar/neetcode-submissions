class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        pq = []
        for i in range(len(nums)):
            heapq.heappush(pq,-nums[i])
        val = 0
        for i in range(k):
            val = heapq.heappop(pq)
        return -val