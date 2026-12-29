#!/usr/bin/env python3
"""Read-only skill inventory. Never follows symlinks or executes package files.
Concurrent changes fail closed when detected. Not a sandbox or malware scanner.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat

MAX_FILE = 16 * 1024 * 1024
MAX_TOTAL = 64 * 1024 * 1024
MAX_FILES = 2000

def inventory(root, max_file=MAX_FILE, max_total=MAX_TOTAL, max_files=MAX_FILES):
    if not hasattr(os, "O_NOFOLLOW") or not hasattr(os, "O_DIRECTORY") or os.open not in os.supports_dir_fd:
        raise ValueError("POSIX descriptor support required; on Windows use WSL")
    root = Path(root)
    if root.is_symlink():
        raise ValueError("symlink root rejected")
    root = root.resolve(strict=True)
    if root in (Path("/"), Path.home()) or not root.is_dir():
        raise ValueError("choose one skill directory")
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    dirflags = flags | os.O_DIRECTORY
    rows, total = [], 0
    root_fd = os.open(root, dirflags)
    try:
        skill_stat = os.stat("SKILL.md", dir_fd=root_fd, follow_symlinks=False)
        if not stat.S_ISREG(skill_stat.st_mode):
            raise ValueError("regular SKILL.md required")
        def walk(fd, prefix="", depth=0):
            nonlocal total
            if depth > 40:
                raise ValueError("directory nesting limit")
            for name in sorted(os.listdir(fd)):
                if name in (".", "..") or "/" in name:
                    raise ValueError("invalid entry")
                rel = prefix + name
                before = os.stat(name, dir_fd=fd, follow_symlinks=False)
                if stat.S_ISLNK(before.st_mode):
                    raise ValueError("symlink rejected")
                if stat.S_ISDIR(before.st_mode):
                    child = os.open(name, dirflags, dir_fd=fd)
                    try:
                        opened = os.fstat(child)
                        if (opened.st_dev, opened.st_ino) != (before.st_dev, before.st_ino):
                            raise ValueError("directory changed")
                        walk(child, rel + "/", depth + 1)
                    finally:
                        os.close(child)
                    continue
                if not stat.S_ISREG(before.st_mode):
                    raise ValueError("special file rejected")
                if before.st_nlink != 1:
                    raise ValueError("hard-linked file rejected")
                if len(rows) >= max_files or before.st_size > max_file or total + before.st_size > max_total:
                    raise ValueError("inventory size limit")
                file_fd = os.open(name, flags, dir_fd=fd)
                try:
                    opened = os.fstat(file_fd)
                    if not stat.S_ISREG(opened.st_mode) or (opened.st_dev, opened.st_ino) != (before.st_dev, before.st_ino):
                        raise ValueError("file changed")
                    digest = hashlib.sha256()
                    count = 0
                    while True:
                        chunk = os.read(file_fd, 65536)
                        if not chunk:
                            break
                        count += len(chunk)
                        if count > max_file or total + count > max_total:
                            raise ValueError("inventory size limit")
                        digest.update(chunk)
                    after = os.fstat(file_fd)
                    if (after.st_size, after.st_mtime_ns, after.st_ctime_ns) != (opened.st_size, opened.st_mtime_ns, opened.st_ctime_ns) or count != opened.st_size:
                        raise ValueError("file changed while reading")
                finally:
                    os.close(file_fd)
                total += count
                rows.append({"path": rel, "bytes": count, "sha256": digest.hexdigest()})
        walk(root_fd)
    finally:
        os.close(root_fd)
    return {"files": rows, "file_count": len(rows), "total_bytes": total,
            "status": "inventoried_not_security_certified", "network_requests": 0}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    try:
        result = inventory(args.root)
    except (ValueError, OSError) as exc:
        print(json.dumps({"status": "blocked", "error": type(exc).__name__}))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
