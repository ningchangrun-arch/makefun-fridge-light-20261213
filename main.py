import os

SENTENCE = (
    "3 a.m. and you're eating your brother's leftover pad thai from the "
    "    "carton, whispering 'just a taste' — at breakfast you'll blame the "
    "dog, who's been at Mum's all week.""
)


def main() -> None:
    assert len(SENTENCE) <= 160 and "\n" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
