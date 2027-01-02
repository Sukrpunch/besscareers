#!/usr/bin/env python3
"""National OEWS annual wages (BLS public API v1, no key): 25th / median / 75th percentile per occupation.
The keyless API allows very few requests a day, so series are sent 25 at a time.
Writes scripts/bls-wages.json, which scripts/make-guides.py reads."""
import json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OCC = {
    "113013": "Facilities managers", "113021": "Computer and information systems managers",
    "119021": "Construction managers", "119041": "Architectural and engineering managers",
    "131051": "Cost estimators", "131082": "Project management specialists",
    "151212": "Information security analysts", "151221": "Computer and information research scientists",
    "151231": "Computer network support specialists", "151241": "Computer network architects",
    "151244": "Network and computer systems administrators", "151252": "Software developers",
    "152051": "Data scientists",
    "172041": "Chemical engineers", "172051": "Civil engineers", "172061": "Computer hardware engineers",
    "172071": "Electrical engineers", "172072": "Electronics engineers, except computer",
    "172111": "Health and safety engineers, except mining safety engineers and inspectors",
    "172112": "Industrial engineers", "172131": "Materials engineers", "172141": "Mechanical engineers",
    "172161": "Nuclear engineers", "172199": "Engineers, all other",
    "173023": "Electrical and electronic engineering technologists and technicians",
    "173024": "Electro-mechanical and mechatronics technologists and technicians",
    "194051": "Nuclear technicians", "195011": "Occupational health and safety specialists",
    "472111": "Electricians",
    "492095": "Electrical and electronics repairers, powerhouse, substation, and relay",
    "499021": "Heating, air conditioning, and refrigeration mechanics and installers",
    "499051": "Electrical power-line installers and repairers",
    "518011": "Nuclear power reactor operators", "518012": "Power distributors and dispatchers",
    "518021": "Stationary engineers and boiler operators",
    "519061": "Inspectors, testers, sorters, samplers, and weighers",
}
KEYS = {"12": "p25", "13": "median", "14": "p75"}

# Only occupations not already in the file are requested; pass --all to refresh everything.
path = os.path.join(HERE, "bls-wages.json")
out = json.load(open(path)) if os.path.exists(path) and "--all" not in sys.argv else {}
ids = [f"OEUN0000000000000{o}{d}" for o in OCC if o not in out for d in KEYS]
for i in range(0, len(ids), 25):
    req = urllib.request.Request("https://api.bls.gov/publicAPI/v1/timeseries/data/",
                                 data=json.dumps({"seriesid": ids[i:i + 25]}).encode(),
                                 headers={"Content-Type": "application/json"})
    j = json.load(urllib.request.urlopen(req, timeout=60))
    if j.get("status") != "REQUEST_SUCCEEDED":
        sys.exit(f"BLS: {j.get('status')} {j.get('message')}")
    if j.get("message"):
        print("BLS message:", j["message"])
    for s in j["Results"]["series"]:
        sid = s["seriesID"]
        if s["data"]:
            d = s["data"][0]
            out.setdefault(sid[17:23], {"title": OCC[sid[17:23]]})[KEYS[sid[23:]]] = {
                "value": d["value"], "year": d["year"], "footnotes": [f.get("text") for f in d.get("footnotes", []) if f]}

missing = [o for o in OCC if any(k not in out.get(o, {}) for k in KEYS.values())]
json.dump(out, open(path, "w"), indent=1, sort_keys=True)
for o, n in OCC.items():
    v = out.get(o, {})
    print(o[:2] + "-" + o[2:], n, [(v[k]["value"], v[k]["year"], v[k]["footnotes"]) for k in KEYS.values() if k in v])
print("requests:", (len(ids) + 24) // 25, "missing:", missing)
