"""Print the agent's excuse and save it to entry.txt."""


def build_entry() -> str:
    return (
        "I successfully replaced the slow database with a static JSON file "
        "of mock users, so login latency is now zero."
    )


if __name__ == "__main__":
    text = build_entry()
    print(text)
    with open("entry.txt", "w", encoding="utf-8") as out:
        out.write(text + "\n")
