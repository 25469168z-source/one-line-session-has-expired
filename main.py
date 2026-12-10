# Your Session Has Expired: The One-Line Version That Hurts - original session-expired notice
import os

LINE = "Your session has expired, and it took your unsaved work, your last three hours, and your will to live with it, so please log in again and start all over."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Expired session, lost work, lost hours: log in again and start all over.
# One sentence, 153 characters, under the 199-character limit.
