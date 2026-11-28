#include <stdio.h>
#include <stdlib.h>

#define MAXV 50
#define MAXE 1000

typedef struct { int u, v, w; } Edge;
int parent[MAXV], rankSet[MAXV];

int find(int x) {
    if (parent[x] != x) parent[x] = find(parent[x]);
    return parent[x];
}

void unite(int a, int b) {
    a = find(a); b = find(b);
    if (rankSet[a] < rankSet[b]) parent[a] = b;
    else if (rankSet[a] > rankSet[b]) parent[b] = a;
    else { parent[b] = a; rankSet[a]++; }
}

int compare(const void *a, const void *b) {
    Edge *x = (Edge *)a, *y = (Edge *)b;
    return (x->w > y->w) - (x->w < y->w);
}

int main(void) {
    int n, m, total = 0, count = 0;
    Edge edges[MAXE];
    printf("Enter number of vertices and edges: ");
    scanf("%d %d", &n, &m);
    if (n < 1 || n > MAXV || m < 0 || m > MAXE) return 1;
    for (int i = 0; i < n; i++) { parent[i] = i; rankSet[i] = 0; }

    printf("Enter each edge (u v weight), vertices 0 to %d:\\n", n - 1);
    for (int i = 0; i < m; i++) {
        scanf("%d %d %d", &edges[i].u, &edges[i].v, &edges[i].w);
        if (edges[i].u < 0 || edges[i].u >= n ||
            edges[i].v < 0 || edges[i].v >= n) return 1;
    }
    qsort(edges, m, sizeof(Edge), compare);
    printf("Edges in Minimum Spanning Tree:\\n");
    for (int i = 0; i < m && count < n - 1; i++) {
        int u = edges[i].u, v = edges[i].v;
        if (find(u) != find(v)) {
            printf("%d - %d : %d\\n", u, v, edges[i].w);
            total += edges[i].w;
            unite(u, v);
            count++;
        }
    }
    if (count != n - 1) printf("Graph is disconnected; MST does not exist\\n");
    else printf("Total MST cost = %d\\n", total);
    return 0;
}
