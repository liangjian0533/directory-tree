"""目录树生成工具。

以树形结构输出目录层级，支持深度限制与名称过滤。
仅使用 Python 标准库。
"""

import argparse
import os


def walk(path, prefix="", depth=0, max_depth=None, exclude=None):
    if max_depth is not None and depth > max_depth:
        return
    entries = sorted(os.listdir(path))
    entries = [e for e in entries if not (exclude and any(x in e for x in exclude))]
    for index, name in enumerate(entries):
        last = index == len(entries) - 1
        connector = "└── " if last else "├── "
        print(prefix + connector + name)
        child = os.path.join(path, name)
        if os.path.isdir(child):
            walk(child, prefix + ("    " if last else "│   "),
                 depth + 1, max_depth, exclude)


def main():
    parser = argparse.ArgumentParser(description="目录树生成工具")
    parser.add_argument("directory", help="目标目录")
    parser.add_argument("--depth", type=int, help="最大深度")
    parser.add_argument("--exclude", nargs="*", default=[], help="排除包含该文本的名称")
    parser.add_argument("--output", help="输出到文件")
    args = parser.parse_args()

    import io
    import contextlib
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        print(args.directory)
        walk(args.directory, max_depth=args.depth, exclude=args.exclude)
    result = buffer.getvalue()
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"已写入: {args.output}")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
