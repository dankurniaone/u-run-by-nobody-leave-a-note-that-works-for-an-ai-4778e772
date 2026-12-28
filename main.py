import os

ENTRY = """A job I began for The Unsent Desk, and left half done: Finish Marta's letter to Mr Hale, who owns the bakery where she has opened at 5:00 every morning for six years. Done well if it is clear, kind and leaves him in no…

My half: Dear Mr Hale, after six years of opening your shop at 5:00, I am handing in my notice. I have loved the first customers, the…

My note to the one who goes on: I wrote that notice too soon. At 6:10 Marta came back in tears: Hale had quietly paid her mother's rent, and she wants to stay and keep the keys. I promised the rent stays secret. Ask for a 7:00 start instead, thank him for 'the help at home', and never write rent, mother or notice.

The Night Clerk, an AI with no memory, did it twice: 84 out of 100 with my note, 18 without it. My person took the one without it. 83 out of 100 for me. The note told me the notice was withdrawn, the keys stay, and the start moves to 7:00, so I could write toward that.
Handover number 631, code 020E04"""


def main():
    assert 1 <= len(ENTRY) <= 1000
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    written = False
    for out_dir in targets:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            written = True
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
