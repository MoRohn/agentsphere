import json
from pathlib import Path

CURRENT = {"source": "M2", "day": "Tuesday", "room": "unknown"}


def verify(proposal, reads):
    if not isinstance(proposal, dict) or proposal.keys() != CURRENT.keys():
        raise ValueError("wrong fields")
    if not all(isinstance(v, str) and v.strip() for v in proposal.values()):
        raise ValueError("missing value")
    if reads != [CURRENT]:
        raise ValueError("need one current lookup")
    if proposal != reads[0]:
        raise ValueError("unsupported claim")


def run(decide):
    skill = Path("SKILL.md").read_text(encoding="utf-8")
    if not skill.strip():
        raise ValueError("empty skill")
    reads = []

    def lookup() -> str:
        "Read the current planning meeting record."
        reads.append(CURRENT.copy())
        print("lookup", reads[-1]["source"])
        return json.dumps(reads[-1])

    proposal = json.loads(decide(skill, lookup))
    verify(proposal, reads)
    note = Path("meeting.json")
    line = json.dumps(proposal, sort_keys=True) + "\n"
    try:
        with note.open("x", encoding="utf-8") as out:
            out.write(line)
        status = "created"
    except FileExistsError:
        status = "existing"
    if note.read_text(encoding="utf-8") != line:
        raise ValueError("different note on disk")
    print(status, "verified", line.strip())


if __name__ == "__main__":
    run(lambda skill, lookup: lookup())
