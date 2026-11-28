#include <stdio.h>

int linearSearch(int a[], int n, int key) {
    for (int i = 0; i < n; i++)
        if (a[i] == key) return i;
    return -1;
}

int binarySearch(int a[], int n, int key) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == key) return mid;
        if (a[mid] < key) low = mid + 1;
        else high = mid - 1;
    }
    return -1;
}

int main(void) {
    int n, a[1000], key, choice, pos;
    printf("Enter number of elements: ");
    scanf("%d", &n);
    if (n < 1 || n > 1000) return 1;
    printf("Enter elements in ascending order: ");
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    printf("Enter element to search: ");
    scanf("%d", &key);
    printf("1.Linear Search 2.Binary Search: ");
    scanf("%d", &choice);

    if (choice == 1) pos = linearSearch(a, n, key);
    else if (choice == 2) pos = binarySearch(a, n, key);
    else { printf("Invalid choice\\n"); return 1; }

    if (pos == -1) printf("Element not found\\n");
    else printf("Element found at position %d\\n", pos + 1);
    return 0;
}
