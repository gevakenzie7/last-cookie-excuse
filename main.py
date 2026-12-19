import os

ENTRY = (
    "I only meant to move it, but at 11:47 it broke, so I ate both halves "
    "and signed Dave's name on Santa's note."
)

assert 1 <= len(ENTRY) <= 120, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.startswith("I only meant to move it"), "literal excuse voice stays first"
assert ENTRY.endswith("Santa's note."), "sting stays last"
assert "11:47" in ENTRY and "both halves" in ENTRY, "causal numbers stay"
assert ENTRY.count("Dave") == 1, "one named victim"
assert len(ENTRY) == 108, "exact judged length"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
