class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        
        max = 0
        last = 0

        for num in nums:
            if num == 1:
                last += 1

            if num == 0:
                last = 0

            if last > max:
                max = last

        return max