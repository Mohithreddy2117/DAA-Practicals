#include <stdio.h>
#include <limits.h>

#define MAX 15
#define INF 1000000000

int n, cost[MAX][MAX], dp[1 << MAX][MAX];

int minCost(int mask, int pos) {
    if (mask == (1 << n) - 1) return cost[pos][0];
    if (dp[mask][pos] != -1) return dp[mask][pos];

    int ans = INF;
    for (int city = 0; city < n; city++)
        if (!(mask & (1 << city)) && cost[pos][city] < INF) {
            int next = minCost(mask | (1 << city), city);
            if (next < INF && cost[pos][city] + next < ans)
                ans = cost[pos][city] + next;
        }
    return dp[mask][pos] = ans;
}

int main(void) {
    printf("Enter number of cities (maximum %d): ", MAX);
    scanf("%d", &n);
    if (n < 2 || n > MAX) return 1;
    printf("Enter cost matrix (use %d for no route):\\n", INF);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &cost[i][j]);

    for (int mask = 0; mask < (1 << n); mask++)
        for (int j = 0; j < n; j++) dp[mask][j] = -1;

    int answer = minCost(1, 0);
    if (answer >= INF) printf("No complete tour exists\\n");
    else printf("Minimum tour cost (starting and ending at city 0) = %d\\n", answer);
    return 0;
}
