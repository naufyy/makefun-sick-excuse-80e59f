import os

ENTRY = (
    "Morning, Priya — I have to decline the 9:30 standup in person: "
    "my body RSVP'd 'no' at 6:12, then forwarded the invite to the bathroom floor."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
