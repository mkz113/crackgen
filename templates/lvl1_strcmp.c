#include <stdio.h>
#include <string.h>   // for strcmp

int main(int argc, char **argv) {
    // argc = number of words on the command line: "./t test123" = 2
    if (argc != 2) {
        puts("Usage: ./crackme <password>");
        return 1;
    }

    // argv[0] = "./t" (the program name), argv[1] = the password you typed
    // strcmp returns 0 when the strings are equal (the difference between them is 0)
    if (strcmp(argv[1], "{{PASSWORD}}") == 0) {
        puts("{{FLAG}}");
        return 0;     // 0 = success, which is what echo $? shows
    }

    puts("Nope.");
    return 1;
}