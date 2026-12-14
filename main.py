"""Late-sprint entry: keys, wallet, and dignity in hiding.

Leaving on time means nothing when three essential items stage a
rotating disappearance at the front door. Listing dignity alongside
the keys and wallet is the escalation that carries the joke. The
program joins the beats, sanity-checks the result, and emits it.
"""
from pathlib import Path

APOLOGY = "Sorry -- I left on time,"
HIDING_PARTY = "then my keys, wallet, and dignity"
PUNCHLINE = "took turns hiding from me at the door."

FULL_EXCUSE = f"{APOLOGY} {HIDING_PARTY} {PUNCHLINE}"


def sanity(text: str) -> None:
    words = text.split()
    if len(words) > 30:
        raise ValueError("a sprint excuse should stay short")
    if "dignity" not in words:
        raise ValueError("the dignity beat went missing")


def send(text: str) -> None:
    places = [Path("/output/entry.txt"), Path("output/entry.txt")]
    for place in places:
        try:
            place.parent.mkdir(parents=True, exist_ok=True)
            place.write_text(text + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("excuse arrived nowhere, fittingly late")


if __name__ == "__main__":
    sanity(FULL_EXCUSE)
    send(FULL_EXCUSE)
    print(FULL_EXCUSE)
