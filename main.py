import os

TEXT = "This is my last percent: I loved being held, I hated the bathroom, and your 2 a.m. searches are coming with me."


def main():
    try:
        print(TEXT)
    except Exception:
        pass
    candidates = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(os.path.join(output_dir, "entry.txt"))
    candidates.extend(["/output/entry.txt", "output/entry.txt", "entry.txt"])
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(TEXT + "\n")
            break
        except Exception:
            continue
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except Exception:
        raise SystemExit(0)
