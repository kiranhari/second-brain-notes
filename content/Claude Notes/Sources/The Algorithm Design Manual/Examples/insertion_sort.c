/* insertion_sort.c
 * Reproduced verbatim (translated from the book's pseudo-C to compilable C)
 * from Chapter 1, "Introduction to Algorithm Design," The Algorithm Design
 * Manual, 2nd ed., Steven S. Skiena, p.4.
 *
 * The book shows this as the canonical first example of "an algorithm":
 * start with a single (trivially sorted) element, then incrementally
 * insert each remaining element into its correct position.
 */
#include <stdio.h>

typedef int item;

void swap(item *a, item *b) {
    item t = *a;
    *a = *b;
    *b = t;
}

void insertion_sort(item s[], int n) {
    int i, j; /* counters */
    for (i = 1; i < n; i++) {
        j = i;
        while ((j > 0) && (s[j] < s[j - 1])) {
            swap(&s[j], &s[j - 1]);
            j = j - 1;
        }
    }
}

int main(void) {
    item a[] = {5, 3, 1, 4, 2, 9, 0, 6};
    int n = sizeof(a) / sizeof(a[0]);
    int i;

    printf("Before: ");
    for (i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");

    insertion_sort(a, n);

    printf("After:  ");
    for (i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");

    return 0;
}
