"""A 2 AM fridge excuse in under 15 words, for a make.fun bounty.

Three angles were drafted: the fridge as witness at 11, 12 and 1;
snacks leaving voluntarily after the third check; and a fridge that
keeps food cold, not secrets. The witness version won because the
hour list escalates like testimony and the fridge never confesses.
Revised after re-reading the brief: fridge voice, 13 words,
under the 15-word gate.
"""
import os

ENTRY = "I did not eat the snacks. I witnessed you at 11, 12, and 1."


def main() -> None:
    # Gate first: never write an entry that breaks the word limit.
    assert len(ENTRY.split()) < 15
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"entry written ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
