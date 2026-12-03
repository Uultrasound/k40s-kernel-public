#!/usr/bin/env python3
"""Inject KernelSU v0.9.5 manual hooks into a 4.19 kernel tree.

Usage: python3 ksu_hooks.py <kernel_root>

Idempotent: skips a file that already contains the hook call.
"""
import os
import sys

EXEC_EXTERN = """extern bool ksu_execveat_hook __read_mostly;
extern int ksu_handle_execveat(int *fd, struct filename **filename_ptr, void *argv,
			void *envp, int *flags);
extern int ksu_handle_execveat_sucompat(int *fd, struct filename **filename_ptr,
				 void *argv, void *envp, int *flags);

"""

EXEC_BODY = """	if (unlikely(ksu_execveat_hook))
		ksu_handle_execveat(&fd, &filename, &argv, &envp, &flags);
	else
		ksu_handle_execveat_sucompat(&fd, &filename, &argv, &envp, &flags);
"""

OPEN_EXTERN = """extern int ksu_handle_faccessat(int *dfd, const char __user **filename_user, int *mode,
			 int *flags);

"""

OPEN_BODY = """	ksu_handle_faccessat(&dfd, &filename, &mode, NULL);
"""

RW_EXTERN = """extern bool ksu_vfs_read_hook __read_mostly;
extern int ksu_handle_vfs_read(struct file **file_ptr, char __user **buf_ptr,
			size_t *count_ptr, loff_t **pos);

"""

RW_BODY = """	if (unlikely(ksu_vfs_read_hook))
		ksu_handle_vfs_read(&file, &buf, &count, &pos);
"""

STAT_EXTERN = """extern int ksu_handle_stat(int *dfd, const char __user **filename_user, int *flags);

"""

STAT_BODY = """	ksu_handle_stat(&dfd, &filename, &flags);
"""


def inject(text, anchor, extern, body, tag):
    if tag in text:
        print("  [skip] already patched: %s" % tag)
        return text
    i = text.find(anchor)
    if i < 0:
        raise SystemExit("  [FAIL] anchor not found: %s" % anchor)
    brace = text.find("{", i)
    if brace < 0:
        raise SystemExit("  [FAIL] opening brace not found after: %s" % anchor)
    eol = text.find("\n", brace)
    text = text[: eol + 1] + body + text[eol + 1:]
    i = text.find(anchor)
    line_start = text.rfind("\n", 0, i) + 1
    text = text[:line_start] + extern + text[line_start:]
    print("  [ok] patched: %s" % tag)
    return text


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: ksu_hooks.py <kernel_root>")
    root = sys.argv[1]

    jobs = [
        ("fs/exec.c",
         "static int do_execveat_common(int fd, struct filename *filename,",
         EXEC_EXTERN, EXEC_BODY, "ksu_handle_execveat"),
        ("fs/open.c",
         "long do_faccessat(int dfd, const char __user *filename, int mode)",
         OPEN_EXTERN, OPEN_BODY, "ksu_handle_faccessat"),
        ("fs/read_write.c",
         "ssize_t vfs_read(struct file *file, char __user *buf, size_t count, loff_t *pos)",
         RW_EXTERN, RW_BODY, "ksu_handle_vfs_read"),
        ("fs/stat.c",
         "int vfs_statx(int dfd, const char __user *filename, int flags,",
         STAT_EXTERN, STAT_BODY, "ksu_handle_stat"),
    ]

    for rel, anchor, extern, body, tag in jobs:
        path = os.path.join(root, rel)
        print(rel)
        with open(path, "r", encoding="utf-8", errors="surrogateescape") as f:
            text = f.read()
        new = inject(text, anchor, extern, body, tag)
        if new != text:
            with open(path, "w", encoding="utf-8", errors="surrogateescape") as f:
                f.write(new)

    print("done")


if __name__ == "__main__":
    main()
