#include <stdio.h>

#define MAX 20
#define INF 999999

int main(void) {
    int n, cost[MAX][MAX], selected[MAX] = {0};
    int edges = 0, total = 0;
    printf("Enter number of vertices: ");
    scanf("%d", &n);
    if (n < 1 || n > MAX) return 1;
    printf("Enter cost adjacency matrix (0 for no edge):\\n");
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            scanf("%d", &cost[i][j]);
            if (i != j && cost[i][j] == 0) cost[i][j] = INF;
        }

    selected[0] = 1;
    printf("Edges in Minimum Spanning Tree:\\n");
    while (edges < n - 1) {
        int min = INF, u = -1, v = -1;
        for (int i = 0; i < n; i++)
            if (selected[i])
                for (int j = 0; j < n; j++)
                    if (!selected[j] && cost[i][j] < min) {
                        min = cost[i][j]; u = i; v = j;
                    }
        if (u == -1) {
            printf("Graph is disconnected\\n");
            return 0;
        }
        printf("%d - %d : %d\\n", u, v, min);
        total += min;
        selected[v] = 1;
        edges++;
    }
    printf("Total MST cost = %d\\n", total);
    return 0;
}
