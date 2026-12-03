#!/usr/bin/env python3
"""Make the Xiaomi munch 4.19 tree link (and still version modules correctly).

Usage: python3 fix_pie.py <kernel_root>

Fix 1 - arch/arm64/Kconfig
    Xiaomi's tree is missing the `select MODULE_REL_CRCS if MODVERSIONS` line
    that mainline arm64 carries. Without it:
      * include/linux/export.h emits absolute `.long __crc_sym` entries
        (CONFIG_MODULE_REL_CRCS unset) -> R_AARCH64_ABS32 in ___kcrctab,
        which a `-shared` (CONFIG_RELOCATABLE) vmlinux link rejects:
            relocation R_AARCH64_ABS32 against `__crc_...'
            can not be used when making a shared object
      * kernel/module.c check_version() reads CRCs as absolute values, while
        a PREL32 table would need the relative path.
    Adding the select fixes both sides consistently.

Fix 2 - include/linux/init.h
    Xiaomi's `__rticdata` puts selinux_state into a special .bss.rtic section
    placed after _end. On a PIE link that overflows ADRP range:
        relocation truncated to fit: R_AARCH64_ADR_PREL_PG_HI21
        against symbol `selinux_state' defined in .bss.rtic
    Neutralizing the attribute moves it back into normal .bss.

Idempotent.
"""
import os
import re
import sys

KCONFIG_ANCHOR = "\tselect HAVE_ARCH_PREL32_RELOCATIONS if !LTO_CLANG\n"
KCONFIG_LINE = "\tselect MODULE_REL_CRCS if MODVERSIONS\n"


def patch(root, rel, fn):
    path = os.path.join(root, rel)
    with open(path, encoding="utf-8", errors="surrogateescape") as f:
        text = f.read()
    new = fn(text)
    if new == text:
        print("  [skip] %s" % rel)
        return
    with open(path, "w", encoding="utf-8", errors="surrogateescape") as f:
        f.write(new)
    print("  [ok]   %s" % rel)


def fix_kconfig(text):
    if "select MODULE_REL_CRCS if MODVERSIONS" in text:
        return text
    if KCONFIG_ANCHOR not in text:
        raise SystemExit("  [FAIL] anchor not found in arch/arm64/Kconfig")
    return text.replace(KCONFIG_ANCHOR, KCONFIG_ANCHOR + KCONFIG_LINE, 1)


def fix_init(text):
    return re.sub(r"#define __rticdata\s+__attribute__\(\(section\(\"\.bss\.rtic\"\)\)\)",
                  "#define __rticdata", text)


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: fix_pie.py <kernel_root>")
    root = sys.argv[1]
    patch(root, "arch/arm64/Kconfig", fix_kconfig)
    patch(root, "include/linux/init.h", fix_init)
    print("done")


if __name__ == "__main__":
    main()
