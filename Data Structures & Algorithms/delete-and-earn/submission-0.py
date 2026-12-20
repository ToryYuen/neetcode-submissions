class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        count = {}
        for n in nums:
            cnt = count.get(n, 0) + 1
            count[n] = cnt

        nums = sorted(list(set(nums)))
        earn1, earn2 = 0, 0 # n-2, n-1

        for i in range(len(nums)):
            currEarn = nums[i] * count[nums[i]]
            if i > 0 and nums[i] == nums[i - 1] + 1: # adjacent
                tmp = earn2
                earn2 = max(earn2, currEarn + earn1)
                earn1 = tmp
            else:
                tmp = earn2
                earn2 = currEarn + earn2
                earn1 = tmp
        
        return earn2