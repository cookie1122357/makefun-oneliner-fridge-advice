import os

# One line of terrible advice, spoken by the fridge itself, honestly trying to help.
LINE = "That yogurt's just a little swollen — it's still breathing, which means it's fresh. Eat it before it learns to walk."

def main():
    text = LINE.strip()
    if not text or len(text) > 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
