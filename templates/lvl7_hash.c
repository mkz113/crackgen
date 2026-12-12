#include <stdio.h>
#include <stdint.h>

static const unsigned char eflag[] = { {{EFLAG}} };
static const unsigned char enope[] = { {{ENOPE}} };

static void say(const unsigned char *s, size_t n) {
    char buf[128];
    for (size_t i = 0; i < n; i++) buf[i] = s[i] ^ {{K2}};
    buf[n] = 0;
    puts(buf);
}

// djb2 hash: one-way, you can NOT reverse it → brute-force (4 lowercase letters) or patch
static uint32_t djb2(const char *s) {
    uint32_t h = 5381;
    while (*s) h = h * 33 + (unsigned char)*s++;
    return h;
}

int main(int argc, char **argv) {
    if (argc != 2) { say(enope, sizeof(enope)); return 1; }
    if (djb2(argv[1]) == {{HASH}}u) { say(eflag, sizeof(eflag)); return 0; }
    say(enope, sizeof(enope));
    return 1;
}
