"""The "adult content" mark of the mods in our modlists, kept in authors_adult.json (Legal 02.12.2026).
Run before rebuilding the "Mod authors" page:  python _tools/get_authors_adult.py <folder with the launcher's addons>
Public Nexus API (GraphQL v2, no key), by hand only: not a scheduled task (Legal). Asks only about mods that are not
in the file yet; a mod not in the file is not shown on the page.
"""
import json
import os
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_authors as A  # noqa: E402

Q = ("query($ids:[CompositeDomainWithIdInput!]!){legacyModsByDomain(ids:$ids){nodes{modId adultContent game{domainName}}}}")


def wanted(folder):
    out = set()
    for key, _, _ in A.GAMES:
        about = json.load(open(os.path.join(folder, f"{key}-about.json"), encoding="utf-8"))["mods"]
        for m in json.load(open(os.path.join(folder, f"{key}-main.json"), encoding="utf-8"))["mods"]:
            p = A.page_id(m, about.get(m.get("modFolder", ""), {}))
            if p:
                out.add(p)
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("нужна папка addons лаунчера")
    data, all_ids = A.ADULT, wanted(sys.argv[1])
    new = sorted(all_ids - set(data["adult"]) - set(data["ok"]))
    for i in range(0, len(new), 20):  # the API answers about at most 20 mods at a time
        ids = [{"gameDomain": x.split("/")[0], "modId": int(x.split("/")[1])} for x in new[i:i + 20]]
        req = urllib.request.Request("https://api.nexusmods.com/v2/graphql", json.dumps({"query": Q, "variables": {"ids": ids}}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "FunkyLauncher-tools"})
        d = json.load(urllib.request.urlopen(req, timeout=60))
        if d.get("errors"):
            sys.exit(str(d["errors"]))
        for n in d["data"]["legacyModsByDomain"]["nodes"]:
            data["adult" if n["adultContent"] else "ok"].append(f"{n['game']['domainName']}/{n['modId']}")
        time.sleep(10)  # Nexus: no more than one request every 10 s (11.12)
    for k in ("adult", "ok"):
        data[k] = sorted(set(data[k]))
    data["checked"] = time.strftime("%Y-%m-%d") if new else data["checked"]
    with open(A.ADULT_FILE, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=0)
    left = sorted(all_ids - set(data["adult"]) - set(data["ok"]))
    print(f"модов {len(all_ids)}, спрошено новых {len(new)}, 18+ в файле {len(data['adult'])}, без ответа (на странице не будет): {left}")
