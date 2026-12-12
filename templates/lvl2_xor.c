#include <stdio.h>
#include <string.h>

// encrypted bytes, filled in by gen.py, e.g. {0x2d,0x69,...}
static const unsigned char enc[] = { {{ENC}} };

int main(int argc, char **argv) {
    if (argc != 2) { puts("Usage: ./crackme <password>"); return 1; }
    char *in = argv[1];
    if (strlen(in) != sizeof(enc)) { puts("Nope."); return 1; }  // length check
    for (size_t i = 0; i < sizeof(enc); i++)
        if ((unsigned char)(in[i] ^ {{KEY}}) != enc[i]) { puts("Nope."); return 1; }
    puts("{{FLAG}}");
    return 0;
}