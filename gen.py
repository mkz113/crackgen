#!/usr/bin/env python3
# crackgen - generates random crackmes from C templates
import random, string, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parent
TPL  = ROOT / "templates"
OUT  = ROOT / "out"

# level number → template file
LEVELS = {
    "1": "lvl1_strcmp.c",   # script kiddie: plain strcmp
    "2": "lvl2_xor.c",      # easy: single-byte XOR
    "3": "lvl3_num.c",      # easy+: number XOR mask
    "4": "lvl4_roll.c",     # medium: rolling XOR (key + i)
    "5": "lvl5_hard.c",     # hard: anti-debug + split key
    "6": "lvl6_strings.c",  # hard+: all strings encrypted
    "7": "lvl7_hash.c",     # hard+: one-way hash → brute-force or patch
    "8": "lvl8_patch.c",    # patch me: no password exists
}

def rand_word(n=8, chars=string.ascii_lowercase + string.digits):
    return "".join(random.choice(chars) for _ in range(n))

def xor_enc(s, key):
    # "ab", key 0x5a → "0x3b,0x38"
    return ",".join(f"0x{ord(c) ^ key:02x}" for c in s)

def roll_enc(s, key):
    # & 0xff keeps 1 byte, same as (unsigned char) in C
    return ",".join(f"0x{ord(c) ^ ((key + i) & 0xff):02x}" for i, c in enumerate(s))

def add_enc(s, add):
    return ",".join(f"0x{(ord(c) + add) & 0xff:02x}" for c in s)

def djb2(s):
    # same hash as in lvl7_hash.c; & 0xffffffff = 32-bit overflow like uint32_t
    h = 5381
    for c in s:
        h = (h * 33 + ord(c)) & 0xffffffff
    return h

def render(src, values):
    for placeholder, val in values.items():
        src = src.replace(placeholder, str(val))
    return src

def build(level, name):
    # 1. random secrets
    pw   = rand_word()
    pw4  = rand_word(4, string.ascii_lowercase)  # short, so lvl7 is brute-forceable
    flag = "FLAG{" + rand_word(12) + "}"
    key  = random.randint(1, 255)       # password XOR key
    k2   = random.randint(1, 255)       # string-encryption key (lvl6-8)
    n    = random.randint(1000, 99999)  # lvl3 secret number
    a    = random.randint(1, 0xffff)    # lvl3 mask
    add  = random.randint(1, 50)        # lvl5 second half
    h    = len(pw) // 2                 # lvl5 split point

    # 2. fill in the template
    values = {
        "{{PASSWORD}}": pw, "{{FLAG}}": flag,
        "{{ENC}}": xor_enc(pw, key), "{{KEY}}": hex(key),
        "{{A}}": hex(a), "{{B}}": hex(n ^ a),
        "{{ENC_ROLL}}": roll_enc(pw, key),
        "{{ENC1}}": xor_enc(pw[:h], key), "{{ENC2}}": add_enc(pw[h:], add), "{{ADD}}": add,
        "{{EFLAG}}": xor_enc(flag, k2), "{{ENOPE}}": xor_enc("Nope.", k2), "{{K2}}": hex(k2),
        "{{HASH}}": hex(djb2(pw4)),
    }
    src = render((TPL / LEVELS[level]).read_text(), values)

    # 3. write, compile (stripped), delete the source
    OUT.mkdir(exist_ok=True)
    c_file = OUT / f"{name}.c"
    c_file.write_text(src)
    subprocess.run(["gcc", "-O0", "-s", str(c_file), "-o", str(OUT / name)], check=True)
    c_file.unlink()

    # 4. save the answer separately
    answer = {"3": n, "7": pw4, "8": "(patch the binary)"}.get(level, pw)
    (OUT / f"{name}.solution").write_text(f"answer={answer}\nflag={flag}\n")
    print(f"[+] level {level} → out/{name}")

if __name__ == "__main__":
    # python3 gen.py → all levels | python3 gen.py 6 7 → only those
    chosen = sys.argv[1:] or list(LEVELS)
    for lvl in chosen:
        build(lvl, f"chall0{lvl}")
