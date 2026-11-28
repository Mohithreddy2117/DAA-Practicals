#include <stdio.h>
#include <limits.h>

int main(void) {
    int n, coins[100], amount, dp[10001], used[10001];
    printf("Enter number of coin denominations: ");
    scanf("%d", &n);
    if (n < 1 || n > 100) return 1;
    printf("Enter coin denominations: ");
    for (int i = 0; i < n; i++) {
        scanf("%d", &coins[i]);
        if (coins[i] <= 0) return 1;
    }
    printf("Enter amount: ");
    scanf("%d", &amount);
    if (amount < 0 || amount > 10000) return 1;

    dp[0] = 0; used[0] = -1;
    for (int i = 1; i <= amount; i++) {
        dp[i] = INT_MAX;
        used[i] = -1;
    }
    for (int x = 1; x <= amount; x++)
        for (int j = 0; j < n; j++)
            if (coins[j] <= x && dp[x - coins[j]] != INT_MAX &&
                dp[x - coins[j]] + 1 < dp[x]) {
                dp[x] = dp[x - coins[j]] + 1;
                used[x] = j;
            }

    if (dp[amount] == INT_MAX) {
        printf("Change cannot be made\\n");
    } else {
        printf("Minimum number of coins = %d\\n", dp[amount]);
        printf("Coins used: ");
        int x = amount;
        while (x > 0) {
            int c = coins[used[x]];
            printf("%d ", c);
            x -= c;
        }
        printf("\\n");
    }
    return 0;
}
