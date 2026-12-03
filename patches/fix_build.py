#!/usr/bin/env python3
"""Fix known broken files in CN-Scars thirteen kernel tree so it builds
under plain 'make' (it was maintained against a different build flow)."""
import re
from pathlib import Path


def fix_proc_fns():
    p = Path('arch/arm64/include/asm/proc-fns.h')
    s = p.read_text()
    pattern = re.compile(
        r'void cpu_soft_restart\(phys_addr_t cpu_reset,\s*unsigned long addr\)\s*__attribute__\(\(noreturn\)\);')
    new_s, n = pattern.subn('/* removed: conflicts with cpu-reset.h 4-arg static inline */', s)
    if n == 0:
        raise SystemExit('proc-fns.h pattern not found')
    p.write_text(new_s)
    print('proc-fns.h: removed old 2-arg declaration')


def fix_taskstats():
    p = Path('kernel/taskstats.c')
    lines = p.read_text().split('\n')
    for i, line in enumerate(lines):
        if line.strip() == '#elif':
            lines[i] = line.replace('#elif', '#else')
            print(f'taskstats.c: line {i + 1} #elif -> #else')
            break
    else:
        raise SystemExit('taskstats.c: bare #elif not found')
    p.write_text('\n'.join(lines))


def fix_huge_memory():
    p = Path('mm/huge_memory.c')
    s = p.read_text()
    if 'try_to_unmap(page, ttu_flags);' not in s:
        raise SystemExit('huge_memory.c pattern not found')
    s = s.replace('try_to_unmap(page, ttu_flags);', 'try_to_unmap(page, ttu_flags, NULL);')
    p.write_text(s)
    print('huge_memory.c: try_to_unmap gained vma arg')


if __name__ == '__main__':
    fix_proc_fns()
    fix_taskstats()
    fix_huge_memory()
    print('all build fixes applied')
