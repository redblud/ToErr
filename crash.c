#include <stdio.h>

int main() {
    int my_array[5];
    int *ptr;

    // Mistake 1: Missing semicolon
    my_array[0] = 10
    
    // Mistake 2: Using a variable we never declared
    total = 100;

    // Mistake 3: Assigning a raw integer directly to a pointer
    ptr = 500;

    printf("Done!\n");
    return 0;
}