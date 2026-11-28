#include <stdio.h>

int max(int a, int b) { return (a > b) ? a : b; }

int main(void) {
    int n, capacity, weight[100], profit[100], dp[101][1001];
    printf("Enter number of items: ");
    scanf("%d", &n);
    if (n < 1 || n > 100) return 1;
    printf("Enter capacity: ");
    scanf("%d", &capacity);
    if (capacity < 0 || capacity > 1000) return 1;

    for (int i = 1; i <= n; i++) {
        printf("Enter weight and profit of item %d: ", i);
        scanf("%d %d", &weight[i], &profit[i]);
    }

    for (int i = 0; i <= n; i++)
        for (int w = 0; w <= capacity; w++) {
            if (i == 0 || w == 0) dp[i][w] = 0;
            else if (weight[i] <= w)
                dp[i][w] = max(profit[i] + dp[i - 1][w - weight[i]],
                               dp[i - 1][w]);
            else dp[i][w] = dp[i - 1][w];
        }

    printf("Maximum profit = %d\\n", dp[n][capacity]);
    printf("Selected item numbers: ");
    int w = capacity;
    for (int i = n; i > 0; i--)
        if (dp[i][w] != dp[i - 1][w]) {
            printf("%d ", i);
            w -= weight[i];
        }
    printf("\\n");
    return 0;
}
