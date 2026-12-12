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
    "4": "lvl4_roll.c",
    "5": "lvl5_hard.c",     # hard: anti-debug + split key
}

def rand_word(n=8):
    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(n))

def xor_enc(pw, key):
    # "ab", key 0x5a → "0x3b,0x38"
    return ",".join(f"0x{ord(c) ^ key:02x}" for c in pw)

def roll_enc(pw, key):
    return ",".join(f"0x{ord(c) ^ ((key + i) & 0xff):02x}" for i, c in enumerate(pw))

def add_enc(s, add):
    return ",".join(f"0x{(ord(c) + add) & 0xff:02x}" for c in s)

def render(src, values):
    # replace every {{PLACEHOLDER}} with its value
    for placeholder, val in values.items():
        src = src.replace(placeholder, str(val))
    return src

def build(level, name):
    # 1. random secrets
    pw   = rand_word()
    flag = "FLAG{" + rand_word(12) + "}"
    key  = random.randint(1, 255)          # 1-byte XOR key
    n    = random.randint(1000, 99999)     # secret number (lvl3)
    a    = random.randint(1, 0xffff)       # XOR mask (lvl3)
    add  = random.randint(1, 50)
    h = len(pw) // 2 # split point

    # 2. fill in the template (each level only uses what it needs)
    values = {
        "{{PASSWORD}}": pw, "{{FLAG}}": flag,
        "{{ENC}}": xor_enc(pw, key), "{{KEY}}": hex(key),
        "{{A}}": hex(a), "{{B}}": hex(n ^ a),   # n ^ a = b  →  solver: b ^ a = n
        "{{ENC_ROLL}}": roll_enc(pw, key),
        "{{ENC1}}": xor_enc(pw[:h], key), # pw [:h] = first half
        "{{ENC2}}": add_enc(pw[h:], add),   # pw[h:] = second half
        "{{ADD}}": add,
    }
    src = render((TPL / LEVELS[level]).read_text(), values)

    # 3. write, compile (stripped), delete the source
    OUT.mkdir(exist_ok=True)
    c_file = OUT / f"{name}.c"
    c_file.write_text(src)
    subprocess.run(["gcc", "-O0", "-s", str(c_file), "-o", str(OUT / name)], check=True)
    c_file.unlink()

    # 4. save the answer separately
    answer = n if level == "3" else pw
    (OUT / f"{name}.solution").write_text(f"answer={answer}\nflag={flag}\n")
    print(f"[+] level {level} → out/{name}")

if __name__ == "__main__":
    # usage: python3 gen.py        → all levels
    #        python3 gen.py 2      → only level 2
    chosen = sys.argv[1:] or list(LEVELS)
    for lvl in chosen:
        build(lvl, f"chall0{lvl}")