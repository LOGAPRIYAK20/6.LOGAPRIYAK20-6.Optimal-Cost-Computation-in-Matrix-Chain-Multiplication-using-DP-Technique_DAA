def matrix_chain_order(p):
    n = len(p) - 1

    # dp[i][j] = minimum cost to multiply Ai...Aj
    dp = [[0] * n for _ in range(n)]

    # Chain length
    for length in range(2, n + 1):

        for i in range(n - length + 1):
            j = i + length - 1

            dp[i][j] = float('inf')

            # Try every possible split
            for k in range(i, j):

                cost = (
                    dp[i][k]
                    + dp[k + 1][j]
                    + p[i] * p[k + 1] * p[j + 1]
                )

                dp[i][j] = min(dp[i][j], cost)

    return dp[0][n - 1]


# Matrix dimensions:
# A1 = 10x20
# A2 = 20x30
# A3 = 30x40
# A4 = 40x30

p = [10, 20, 30, 40, 30]

print("Minimum multiplication cost:", matrix_chain_order(p))