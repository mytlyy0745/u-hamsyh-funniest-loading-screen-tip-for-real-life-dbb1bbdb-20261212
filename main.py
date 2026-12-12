"""Joke mechanism: fake-helpful loading-screen voice ('Tip:', second person,
game vocabulary) applied to laundry, the classic never-ending adult chore —
'respawning' says the pile always comes back, however often you clear it.
'No save point' is purer loading-screen vocabulary than 'never saves
progress', and 'fold it today' names the exact chore players dodge. The
clean turn is the pile 'evolving into a chair' — the universal fate of
clean clothes — which lands in one sentence inside the word cap.
"""

import os

LINE = 'Tip: Laundry is a respawning side quest with no save point; fold it today, or tomorrow the pile evolves into a chair.'


def main() -> None:
    assert 1 <= len(LINE) <= 145, "char cap with margin"
    assert len(LINE.split()) <= 22, "word cap with margin"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
