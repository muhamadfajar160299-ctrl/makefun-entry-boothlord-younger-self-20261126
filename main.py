import os
# Output is written only to the directory from MAKEFUN_OUTPUT_DIR.


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = (
        "Kid, stop waiting to be picked \u2014 the little agents you build "
        "alone at 3 a.m. are the ones that finally pay you back."
    )
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
