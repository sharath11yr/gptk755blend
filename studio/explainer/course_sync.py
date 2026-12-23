"""Bring the pictures of a lesson up to date without recording the voice again.  python3 course_sync.py lesson.json props.json"""
import json, sys
J = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); E = P["ep"]
assert [b["say"] for b in E["beats"]] == [b["say"] for b in J["beats"]], "the script changed: record the voice again first"
for b, j in zip(E["beats"], J["beats"]): b["cap"] = j.get("cap", ""); b["scene"] = j["scene"]
for k in ("sets", "chapters", "title", "early"): E[k] = J.get(k, E.get(k))
json.dump(P, open(sys.argv[2], "w"), ensure_ascii=False); print("pictures up to date,", len(E["beats"]), "beats")
