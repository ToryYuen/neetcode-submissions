class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l = 0
        closest = float('inf')
        for i, val in enumerate(arr):
            dis = abs(x - val)
            if dis < closest:
                l = i
                closest = dis
            
        r = l
        while (r - l + 1) < k:
            l_dis = abs(arr[l - 1] - x) if l > 0 else float('inf')
            r_dis = abs(arr[r + 1] - x) if r < len(arr) - 1 else float('inf')

            if l_dis == float('inf') and r_dis == float('inf'):
                break
            if l_dis <= r_dis:
                l -= 1
            else:
                r += 1
        return arr[l: r + 1]
