#include <stdio.h>
#include <string.h>

static const unsigned char enc[] = { {{ENC_ROLL}} };

int main(int argc, char **argv) {
    if (argc != 2) { puts("Usage: ./crackme <password>"); return 1; }
    char *in = argv[1];
    if (strlen(in) != sizeof(enc)) { puts("Nope."); return 1; }
    for (size_t i = 0; i < sizeof(enc); i++) {
        unsigned char k = (unsigned char)({{KEY}} + i);   // the key changes per byte
        if ((unsigned char)(in[i] ^ k) != enc[i]) { puts("Nope."); return 1; }
    }
    puts("{{FLAG}}");
    return 0;
}