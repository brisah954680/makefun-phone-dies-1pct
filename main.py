# one-percent-panic-punchline-4417
import os

ENTRY = "My phone hit 1% and died mid-text, so my last words were 'brb' — now my charger is my therapist."


# charger-therapy-session-8823
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


# last-word-brb-guard-1590
if __name__ == "__main__":
    main()
