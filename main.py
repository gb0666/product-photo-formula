import os

ENTRY = "Formula: [product] centered on [clean background], [soft daylight from left], [props that show scale], [eye-level angle], [minimalist style], sharp focus, no text, no watermark. Example: ceramic mug centered on a white background, soft daylight from the left, coffee beans for scale, eye-level angle, minimalist style, sharp focus, no text."
LIMIT = 700


def validate(entry):
    if not entry.strip():
        raise ValueError("entry is empty")
    if len(entry) > LIMIT:
        raise ValueError(f"entry is {len(entry)} chars, limit is {LIMIT}")
    return entry


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
