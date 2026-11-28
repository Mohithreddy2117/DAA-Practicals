#include <stdio.h>

unsigned long long iterativeFactorial(int n) {
    unsigned long long fact = 1;
    for (int i = 2; i <= n; i++) fact *= i;
    return fact;
}

unsigned long long recursiveFactorial(int n) {
    if (n <= 1) return 1;
    return (unsigned long long)n * recursiveFactorial(n - 1);
}

int main(void) {
    int n;
    printf("Enter a number (0 to 20): ");
    scanf("%d", &n);
    if (n < 0 || n > 20) {
        printf("Enter a number between 0 and 20\\n");
        return 1;
    }
    printf("Factorial using iteration: %llu\\n", iterativeFactorial(n));
    printf("Factorial using recursion: %llu\\n", recursiveFactorial(n));
    return 0;
}
