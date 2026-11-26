import os

ENTRY = "That glass parked in my sunbeam, paid no rent, and kept staring at me, so I evicted it from the table."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
