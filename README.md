# crackgen

Random crackme generator for reverse-engineering practice. Every run produces fresh, stripped Linux binaries with new passwords, keys and flags, so you can't memorise the answers. You have to reverse them.

Built as part of my RE & malware analysis learning lab.

## Levels

| Lvl | Difficulty | Technique | Skill trained |
|-----|------------|-----------|---------------|
| 1 | script kiddie | plain `strcmp` | `strings`, `ltrace` |
| 2 | easy | single-byte XOR | finding a key in disassembly, `.rodata` |
| 3 | easy+ | numeric input, XOR mask | `strtol`, reading `cmp` constants |
| 4 | medium | rolling XOR (`key + i`) | loop analysis in Ghidra |
| 5 | hard | `ptrace` anti-debug + split key | anti-debug bypass, multi-stage checks |
| 6 | hard+ | all strings encrypted | when `strings` is useless |
| 7 | hard+ | djb2 hash (one-way) | brute-forcing or patching |
| 8 | patch me | no valid password exists | binary patching (`je` to `jne`) |

## Setup

### 1. Requirements

A Linux x86-64 machine (Kali, Ubuntu, Debian, or WSL2 on Windows). The binaries are ELF, so they won't run natively on Windows or macOS.

```bash
# Debian / Ubuntu / Kali / WSL2
sudo apt update
sudo apt install -y git python3 gcc libc6-dev
```

Check the install:

```bash
python3 --version   # 3.8+
gcc --version
```

### 2. Recommended RE tools

You can solve levels 1–3 with the basics. Levels 4+ are much easier with a disassembler and debugger.

```bash
sudo apt install -y binutils ltrace strace gdb xxd
```

| Tool | Used for | Install |
|------|----------|---------|
| `strings`, `objdump`, `readelf` | triage, disassembly | `binutils` (above) |
| `ltrace` / `strace` | library / system calls | above |
| `gdb` + [pwndbg](https://github.com/pwndbg/pwndbg) | debugging | `git clone https://github.com/pwndbg/pwndbg && cd pwndbg && ./setup.sh` |
| [Ghidra](https://ghidra-sre.org/) | decompiler | `sudo apt install ghidra` (Kali) or download it (needs Java 21) |
| [CyberChef](https://gchq.github.io/CyberChef/) | decoding XOR / hex in the browser | web |

### 3. Get crackgen

```bash
git clone https://github.com/mkz113/crackgen.git
cd crackgen
```

## Usage

```bash
python3 gen.py          # build all 8 levels into out/
python3 gen.py 4 5      # build only levels 4 and 5
ls out/
./out/chall01 <guess>
```

Every run makes **new** secrets. Re-run `gen.py` any time for a fresh set.

Each challenge gets an `out/challNN.solution` file with the answer and the flag. Don't open it until you're done. Tip for sharing: generate the challenges, delete the `.solution` files, and send only the binaries to a friend.

Quick self-test (all levels except 8 should print a flag, and 8 should print `Nope.`):

```bash
python3 gen.py && for l in 1 2 3 4 5 6 7 8; do printf "lvl$l: "; ./out/chall0$l $(sed -n 's/answer=//p' out/chall0$l.solution) 2>/dev/null | head -1; done
```

## Rules of the game

- A level is solved when the binary prints `FLAG{...}`.
- Level 8 has no password: patch the binary. Work on a copy.
- Level 5 detects debuggers (`gdb`, `ltrace`, `strace`) and says `Nope.` even with the right answer. Bypassing that is part of the challenge.
- Level 7 uses a one-way hash. You can't reverse it, so brute-force it (4 lowercase letters) or patch it.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `gcc: command not found` | `sudo apt install gcc libc6-dev` |
| `fatal error: sys/ptrace.h` | `sudo apt install libc6-dev` |
| `Permission denied` running a challenge | `chmod +x out/*` |
| `cannot execute binary file` | You're not on Linux x86-64. Use a Linux VM or WSL2 |
| lvl5 always says `Nope.` | Check `cat /proc/sys/kernel/yama/ptrace_scope`. A value of `3` blocks ptrace for everything |

## How it works

`gen.py` picks random secrets, encrypts them in Python, fills `{{PLACEHOLDERS}}` in a C template from `templates/`, compiles it with `gcc -O0 -s` and deletes the source.

```
templates/lvlN_*.c  ->  gen.py (random secrets + encryption)  ->  gcc -s  ->  out/challNN
```

## Suggested workflow

1. Triage: `file`, `strings -n 6`
2. Dynamic: `ltrace` / `strace`
3. Static: `objdump -d -M intel`, then Ghidra (rename variables!)
4. Debug: `gdb` + pwndbg
5. Solve with Python / CyberChef, or patch

## Roadmap

- [ ] lvl9: mini VM (bytecode interpreter)
- [ ] lvl10: packed binary (UPX, then a custom XOR stub)
- [ ] `--seed` for reproducible builds

## Disclaimer

For education only. All binaries are harmless self-made challenges.
