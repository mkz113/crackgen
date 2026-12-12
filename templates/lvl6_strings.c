#include <stdio.h>
#include <string.h>

// ALL strings are encrypted now: `strings` shows nothing useful
static const unsigned char enc[]   = { {{ENC_ROLL}} };  // password, rolling XOR (lvl4)
static const unsigned char eflag[] = { {{EFLAG}} };     // flag ^ K2
static const unsigned char enope[] = { {{ENOPE}} };     // "Nope." ^ K2

// decrypts a string into a buffer at runtime and prints it
static void say(const unsigned char *s, size_t n) {
    char buf[128];
    for (size_t i = 0; i < n; i++) buf[i] = s[i] ^ {{K2}};
    buf[n] = 0;                      // end the string
    puts(buf);
}

int main(int argc, char **argv) {
    if (argc != 2) { say(enope, sizeof(enope)); return 1; }
    char *in = argv[1];
    if (strlen(in) != sizeof(enc)) { say(enope, sizeof(enope)); return 1; }
    for (size_t i = 0; i < sizeof(enc); i++) {
        unsigned char k = (unsigned char)({{KEY}} + i);
        if ((unsigned char)(in[i] ^ k) != enc[i]) { say(enope, sizeof(enope)); return 1; }
    }
    say(eflag, sizeof(eflag));
    return 0;
}
