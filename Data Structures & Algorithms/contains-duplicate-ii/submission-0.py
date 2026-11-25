class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        l = 0

        for r, val in enumerate(nums):
            if r - l > k:
                window.remove(nums[l])  
                l += 1
            if val in window:
                return True
            window.add(val)

        return False