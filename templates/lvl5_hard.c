#include <stdio.h>
#include <string.h>
#include <sys/ptrace.h>

static const unsigned char enc1[] = { {{ENC1}} };   // first half:  in ^ KEY
static const unsigned char enc2[] = { {{ENC2}} };   // second half: in + ADD

int main(int argc, char **argv) {
    // a process can only be traced ONCE: if gdb/ltrace got there first → -1
    if (ptrace(PTRACE_TRACEME, 0, NULL, NULL) == -1) { puts("Nope."); return 1; }
    if (argc != 2) { puts("Usage: ./crackme <password>"); return 1; }
    char *in = argv[1];
    size_t h = sizeof(enc1);
    if (strlen(in) != h + sizeof(enc2)) { puts("Nope."); return 1; }
    for (size_t i = 0; i < h; i++)
        if ((unsigned char)(in[i] ^ {{KEY}}) != enc1[i]) { puts("Nope."); return 1; }
    for (size_t i = 0; i < sizeof(enc2); i++)
        if ((unsigned char)(in[h + i] + {{ADD}}) != enc2[i]) { puts("Nope."); return 1; }
    puts("{{FLAG}}");
    return 0;
}