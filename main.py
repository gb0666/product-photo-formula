import os

ENTRY = 'Formula: [product] centered on [clean background], [soft daylight from left], [props that show scale], [eye-level angle], [minimalist style], sharp focus, no text, no watermark. Example: ceramic mug centered on a white background, soft daylight from the left, coffee beans for scale, eye-level angle, minimalist style, sharp focus, no text.'
LIMIT = 700

def main():
    assert len(ENTRY) <= LIMIT
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
