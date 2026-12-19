"""Three-word production outage alert with a parenthetical reason.

Form check from the brief: exactly three words before the parenthesis,
one single line, at most 140 characters. The saturated clusters in this
field are rollback-needs-rollback, decorative backups and ghosted
databases, so this entry takes a fresh angle instead: latency as a
custody battle, with the loading spinner as the other parent.
"""

import os

# Revision after a first run: the plain parenthetical explained the joke
# instead of extending it, so it now lands the custody punchline --
# visitation rights, every other weekend, still loading.
ALERT = (
    "Latency Won Custody "
    "(users live with the spinner now; visitation every other weekend)"
)


def main() -> None:
    assert len(ALERT) <= 140, "alert exceeds the 140-character cap"
    assert len(ALERT.split("(", 1)[0].split()) == 3, "alert must be three words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ALERT + "\n")


if __name__ == "__main__":
    main()
