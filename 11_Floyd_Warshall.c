#include <stdio.h>

#define MAX 20
#define INF 99999

int main(void) {
    int n, d[MAX][MAX];
    printf("Enter number of vertices: ");
    scanf("%d", &n);
    if (n < 1 || n > MAX) return 1;
    printf("Enter adjacency matrix (use %d for no edge):\\n", INF);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &d[i][j]);

    for (int k = 0; k < n; k++)
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (d[i][k] != INF && d[k][j] != INF &&
                    d[i][k] + d[k][j] < d[i][j])
                    d[i][j] = d[i][k] + d[k][j];

    printf("All-pairs shortest distance matrix:\\n");
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++)
            if (d[i][j] == INF) printf("INF ");
            else printf("%d ", d[i][j]);
        printf("\\n");
    }
    return 0;
}
