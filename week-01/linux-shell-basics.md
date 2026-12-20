# Linux Shell Basics — Week 1 Notes

## 1. Navigation & Inspection
| Command   | Purpose                                      | Example                |
|-----------|----------------------------------------------|------------------------|
| `pwd`     | Print working directory                      | `pwd`                  |
| `ls -la`  | List all files with details & hidden files   | `ls -la ~/linux-drill` |
| `cd`      | Change directory                             | `cd ..` or `cd ~`      |
| `man`     | Open manual page for a command               | `man mkdir`            |

## 2. File & Directory Manipulation
- `mkdir -p <path>` — Create nested directories (creates parent folders automatically).
- `touch <file>` — Create an empty file or update its timestamp.
- `cp <src> <dest>` — Copy a file (leaves original untouched).
- `mv <src> <dest>` — Move or rename a file/directory.
- `rm <file>` / `rm -r <dir>` — Permanently delete files or folders recursively (no Recycle Bin).

## 3. Text Viewing & Searching
- `cat <file>` — Print entire file contents to terminal.
- `less <file>` — Scroll through a file safely (`q` to quit).
- `head -n <N> <file>` / `tail -n <N> <file>` — View first or last N lines.
- `wc -l <file>` — Count lines in a file.
- `grep -in "<pattern>" <file>` — Search for text (`-i` case-insensitive, `-n` line numbers).

## Key Lesson Learned
- Always use `-p` with `mkdir` when creating nested folders whose parents do not exist yet.
