"""Write the one-line entry for the make.fun bounty to /output/entry.txt."""
import os

LINE = "Works on my machine: I hard-coded my laptop's username, timezone, and the folder I swore I'd rename, then shipped it to 400 people named not-me."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
