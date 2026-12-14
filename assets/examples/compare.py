from helper import CURRENT, verify

cases = [
    (CURRENT, [CURRENT], True),
    (CURRENT, [], False),
    (dict(CURRENT, room="3"), [CURRENT], False),
    (dict(CURRENT, source="M1"), [CURRENT], False),
]
for proposal, receipts, expected in cases:
    before = bool(proposal.get("source"))
    try:
        verify(proposal, receipts)
        after = True
    except ValueError:
        after = False
    print(before, after, expected)
