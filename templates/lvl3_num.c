#include <stdio.h>
#include <stdlib.h>   // strtol

int main(int argc, char **argv) {
    if (argc != 2) { puts("Usage: ./crackme <number>"); return 1; }
    long n = strtol(argv[1], NULL, 0);       // text → number (base 0: accepts 123 or 0x7b)
    if ((n ^ {{A}}) == {{B}}) {              // the answer is NOT visible as one constant
        puts("{{FLAG}}");
        return 0;
    }
    puts("Nope.");
    return 1;
}