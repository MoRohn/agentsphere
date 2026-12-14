import json
from helper import CURRENT, run


def stale(skill, lookup):
    draft = json.loads(lookup())
    draft["room"] = "3"
    return json.dumps(draft)


for decide in [lambda skill, lookup: json.dumps(CURRENT), stale]:
    try:
        run(decide)
    except ValueError as error:
        print("rejected", error)
    else:
        raise RuntimeError("bad proposal passed")
