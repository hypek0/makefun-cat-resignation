import os


LINE = "Dear Bimo, I resign after 1,214 nights as your foot-warmer. Keep the 6 a.m. shift and litter; I'm taking my chair. — Your manager"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
