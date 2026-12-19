import os


LINE = "Dear Bimo, after 1,214 nights the kitten was promoted to my lap; I kept litter and 6am yowling. I resign. Chair's mine. — Your manager"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
