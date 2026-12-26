import os

LINE = (
    "Dear Mrs. Patel: I let him sleep until 8:17 because at 3:04 a.m. he "
    "whispered my name and promised me new batteries — I've told his wife, "
    "so please excuse the lateness and the affair."
)


def check(line):
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
