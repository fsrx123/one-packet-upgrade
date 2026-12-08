import os
LINE = "Crack a six-minute egg into the steaming broth and let its jammy yolk melt through the noodles, turning instant soup into silky, restaurant-rich comfort."
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
