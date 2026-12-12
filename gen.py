#!/usr/bin/env python3
import random, string, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parent          # the folder gen.py lives in
TPL  = ROOT / "templates"
OUT  = ROOT / "out"

def rand_word(n=8):
    # random letters + digits, e.g. "k3x9qa2m"
    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(n))

def xor_enc(pw, key):
    # "ab", key 0x5a → "0x3b,0x38"
    return ",".join(f"0x{ord(c) ^ key:02x}" for c in pw)

def build(level_tpl, name):
    pw   = rand_word()
    flag = "FLAG{" + rand_word(12) + "}"
    key  = random.randint(1, 255)              # a random 1-byte key (0 would encrypt nothing)
    src  = (TPL / level_tpl).read_text()
    src  = (src.replace("{{PASSWORD}}", pw)    # lvl1 uses this
               .replace("{{FLAG}}", flag)
               .replace("{{ENC}}", xor_enc(pw, key))   # lvl2 uses these two
               .replace("{{KEY}}", hex(key)))  # hex(90) → "0x5a"
    c_file = OUT / f"{name}.c"
    c_file.write_text(src)
    subprocess.run(["gcc", "-O0", "-s", str(c_file), "-o", str(OUT / name)], check=True)
    c_file.unlink()
    (OUT / f"{name}.solution").write_text(f"{pw}\nkey={hex(key)}\n{flag}\n")

    print(f"[+] built out/{name}")

if __name__ == "__main__":
    build("lvl1_strcmp.c", "chall01")
    build("lvl2_xor.c", "chall02")