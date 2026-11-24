class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        length = mountainArr.length()

        #find peak
        l, r = 1, length - 2
        peak = r
        while l <= r:
            m = l + (r - l) // 2
            lval, mval, rval = mountainArr.get(m - 1), mountainArr.get(m), mountainArr.get(m + 1)
            if lval < mval < rval:
                l = m + 1
            elif lval > mval > rval:
                r = m - 1
            else:
                peak = m
                break
        
        # left portion
        l, r = 0, peak
        while l <= r:
            m = l + (r - l) // 2
            val = mountainArr.get(m)
            if val < target:
                l = m + 1
            elif val > target:
                r = m - 1
            else:
                return m

        # right portion
        l, r = peak, length - 1
        while l <= r:
            m = l + (r - l) // 2
            val = mountainArr.get(m)
            if val > target:
                l = m + 1
            elif val < target:
                r = m - 1
            else:
                return m 

        return -1      