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

## Usage

Requirements: `python3`, `gcc` (Linux x86-64).

```bash
python3 gen.py          # build all levels
python3 gen.py 4 5      # build only levels 4 and 5
./out/chall04 <guess>
```

Each challenge gets a `out/challNN.solution` file. Don't open it until you're done.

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
