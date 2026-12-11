import os

# velvet-lantern-4817 one percent and the phone just gives up on life
ENTRY = "My phone hits 1% and dies faster than my motivation on a Monday — at least it had the decency to warn me first."


# copper-sparrow-9023 write the joke out before the battery metaphor dies too
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"entry ({len(ENTRY)} chars): {ENTRY}")


# misty-harbor-3176 keep the script runnable from the command line
if __name__ == "__main__":
    main()
