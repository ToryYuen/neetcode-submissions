class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        resLength = 1
        res = 0

        #length = 1
        for i in range(n):
            dp[i][i] = True

        #length = 2
        for i in range(0, n - 1):
            if s[i] == s[i + 1]:
                dp[i][i + 1] = True
                res, resLength = i, 2

        #length = 3
        for i in range(n - 3, -1, -1):
            for j in range(i + 2, n):
                if s[i] == s[j] and dp[i + 1][j - 1]:
                    dp[i][j] = True

                    if (j - i + 1) > resLength:
                        res, resLength = i, (j - i + 1)

        return s[res: res + resLength]
        