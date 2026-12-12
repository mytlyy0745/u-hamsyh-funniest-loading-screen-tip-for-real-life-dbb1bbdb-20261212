"""Joke mechanism: fake-helpful loading-screen voice ('Tip:', second person,
game vocabulary) applied to laundry, the classic never-ending adult chore.
The clean turn is the pile 'evolving into a chair' — the universal fate of
clean clothes — which lands in one sentence inside the word cap.
"""

import os

LINE = 'Tip: Laundry is a daily side quest that never saves progress; finish it today, or tomorrow it evolves into a chair.'


def main() -> None:
    assert 1 <= len(LINE) <= 145, "char cap with margin"
    assert len(LINE.split()) <= 22, "word cap with margin"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
