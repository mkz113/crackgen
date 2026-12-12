#!/usr/bin/env python3
import random, string, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).parent          # the folder gen.py lives in
TPL  = ROOT / "templates"
OUT  = ROOT / "out"

def rand_word(n=8):
    # random letters + digits, e.g. "k3x9qa2m"
    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(n))

def build(level_tpl, name):
    pw   = rand_word()
    flag = "FLAG{" + rand_word(12) + "}"
    src  = (TPL / level_tpl).read_text()                       # read the template
    src  = src.replace("{{PASSWORD}}", pw).replace("{{FLAG}}", flag)  # = sed
    c_file = OUT / f"{name}.c"
    c_file.write_text(src)
    # compile; check=True stops the script if gcc fails
    subprocess.run(["gcc", "-O0", str(c_file), "-o", str(OUT / name)], check=True)
    c_file.unlink()                                            # delete the source = no spoilers
    (OUT / f"{name}.solution").write_text(f"{pw}\n{flag}\n")   # answer in a separate file
    print(f"[+] built out/{name}")

if __name__ == "__main__":
    build("lvl1_strcmp.c", sys.argv[1] if len(sys.argv) > 1 else "chall01")