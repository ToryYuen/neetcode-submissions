class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        ROWS, COLS = len(triangle), len(triangle[-1])
        dp = [[float('inf')] * COLS for _ in range(ROWS)]

        dp[0][0] = triangle[0][0]

        for r in range(ROWS):
            for c in range(len(triangle[r])):
                if r == 0 and c == 0:
                    continue
                
                vertical = dp[r - 1][c] if r > 0 else float('inf')
                adjacent = dp[r - 1][c - 1] if c > 0 else float('inf')

                dp[r][c] = min(vertical, adjacent) + triangle[r][c]

        return min(dp[ROWS - 1])        