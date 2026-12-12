#include <stdio.h>

static const unsigned char eflag[] = { {{EFLAG}} };
static const unsigned char enope[] = { {{ENOPE}} };

static void say(const unsigned char *s, size_t n) {
    char buf[128];
    for (size_t i = 0; i < n; i++) buf[i] = s[i] ^ {{K2}};
    buf[n] = 0;
    puts(buf);
}

// no password exists: 'locked' is always 1. volatile = the compiler must keep the check
volatile int locked = 1;

int main(void) {
    if (locked) { say(enope, sizeof(enope)); return 1; }   // patch this jump!
    say(eflag, sizeof(eflag));
    return 0;
}
