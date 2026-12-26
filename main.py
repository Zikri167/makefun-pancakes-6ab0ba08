import os

ENTRY = "Mix 1c flour, 1 tbsp sugar, 1/2 tsp each salt and soda, 3/4c buttermilk, 1 egg, 2 tbsp cool nutty brown butter; keep lumpy—lazy gluten—rest 10 min, medium pan, flip once as bubbles pop and stay open."


def main():
    line = ENTRY.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
