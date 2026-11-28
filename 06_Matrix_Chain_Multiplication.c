#include <stdio.h>
#include <limits.h>

int main(void) {
    int n, p[101], m[101][101];
    printf("Enter number of matrices: ");
    scanf("%d", &n);
    if (n < 1 || n > 100) return 1;
    printf("Enter %d dimensions: ", n + 1);
    for (int i = 0; i <= n; i++) scanf("%d", &p[i]);

    for (int i = 1; i <= n; i++) m[i][i] = 0;
    for (int len = 2; len <= n; len++) {
        for (int i = 1; i <= n - len + 1; i++) {
            int j = i + len - 1;
            m[i][j] = INT_MAX;
            for (int k = i; k < j; k++) {
                long long cost = (long long)m[i][k] + m[k + 1][j]
                               + (long long)p[i - 1] * p[k] * p[j];
                if (cost < m[i][j]) m[i][j] = (int)cost;
            }
        }
    }
    printf("Minimum number of scalar multiplications = %d\\n", m[1][n]);
    return 0;
}
