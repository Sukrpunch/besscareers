#!/usr/bin/env python3
"""Writes sites/<id>/content/*.mdx from scripts/guides/<id>.py.

Every pay figure comes from scripts/bls-wages.json (see scripts/bls-fetch.py); the guide text
files only name occupation codes. Do not type wages into guide text or edit the .mdx tables by hand.

    python3 scripts/make-guides.py                 # all four sites
    python3 scripts/make-guides.py nuclear robot   # some of them
    python3 scripts/make-guides.py --stats         # print the BLS figures used as home page stats
"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WAGES = json.load(open(os.path.join(HERE, "bls-wages.json")))
SITES = ["nuclear", "gridtech", "datacenter", "robot"]
RELEASE = "May 2025"          # OEWS reference period of the API's latest annual data (year 2025)
RELEASE_YEAR = "2025"
CHECKED = "January 1, 2027"   # date the linked sources were opened
WORDS = {2: "two", 3: "three"}


def wage(code, key):
    row = WAGES[code][key]
    assert row["year"] == RELEASE_YEAR and not row["footnotes"], (code, key, row)
    return int(row["value"])


def dollars(n):
    return f"${n:,}"


def thousands(n):
    return f"${round(n / 1000)}K"


# BLS retired the per-occupation /oes/current/ pages; figures are looked up in its profiles tool by SOC code.
BLS_PROFILES = "https://data.bls.gov/oesprofile/"


def soc(code):
    return f"{code[:2]}-{code[2:]} {WAGES[code]['title']}"


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def render(g):
    medians = sorted(wage(c, "median") for c in g["occ"])
    if len(medians) == 1:
        salary, label = thousands(medians[0]), "US median for the closest occupation"
    else:
        salary = f"{thousands(medians[0])}–{thousands(medians[-1])}"
        label = f"US medians for {WORDS[len(medians)]} related occupations"
    for value in (g["title"], g["desc"], g["role"]):
        assert '"' not in value, value

    pay = table(
        ["Occupation (all industries)", "25th percentile", "Median", "75th percentile"],
        [[WAGES[c]["title"]] + [dollars(wage(c, k)) for k in ("p25", "median", "p75")] for c in g["occ"]],
    )
    faq = "\n\n".join(f"### {q}\n\n{a}" for q, a in g["faq"])
    related = "\n".join(f"- [{ROLE_BY_SLUG[s]}](/{s})" for s in g["related"])
    sources = [f"- [BLS occupation profiles, {RELEASE}]({BLS_PROFILES}): select " + " or ".join(soc(c) for c in g["occ"])]
    sources = "\n".join(sources + [f"- [{t}]({u})" for t, u in g["sources"]])
    do = "\n".join(f"- {x}" for x in g["do"])

    return f"""---
title: "{g['title']}"
description: "{g['desc']}"
salary: "{salary}"
salaryLabel: "{label}"
role: "{g['role']}"
slug: "{g['slug']}"
---

{g['intro']}

## What you'll do

{do}

## What it pays

There is no official government wage series for this exact job title. These are US annual wages for the closest occupations, from the Bureau of Labor Statistics Occupational Employment and Wage Statistics ({RELEASE}). They cover every industry that employs the occupation, not this one alone. Treat them as a benchmark, not an offer.

{pay}

## Skills and tools

{table(["Area", "What to know"], g["skills"])}

## Credentials

{table(["Credential or background", "Why it matters"], g["creds"])}

## How to get in

{g['getin']}

## Common questions

{faq}

## Related roles

{related}

## Sources

{sources}

*Last checked {CHECKED}.*
"""


def load(site):
    spec = importlib.util.spec_from_file_location(site, os.path.join(HERE, "guides", f"{site}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


if __name__ == "__main__":
    if "--stats" in sys.argv:
        for site in SITES:
            for code in load(site).STATS:
                print(site, thousands(wage(code, "median")), WAGES[code]["title"], f"(BLS, {RELEASE})")
        sys.exit()
    stats = {site: [{"value": thousands(wage(c, "median")),
                     "label": f"US median annual wage, {WAGES[c]['title'].lower()} (BLS OEWS, {RELEASE})"}
                    for c in load(site).STATS] for site in SITES}
    with open(os.path.join(ROOT, "lib", "bls-stats.json"), "w") as f:
        json.dump(stats, f, indent=2)
        f.write("\n")
    for site in sys.argv[1:] or SITES:
        guides = load(site).GUIDES
        ROLE_BY_SLUG = {g["slug"]: g["role"] for g in guides}
        assert len(ROLE_BY_SLUG) == len(guides) and 8 <= len(guides) <= 12, (site, len(guides))
        dest = os.path.join(ROOT, "sites", site, "content")
        os.makedirs(dest, exist_ok=True)
        for g in guides:
            with open(os.path.join(dest, g["slug"] + ".mdx"), "w") as f:
                f.write(render(g))
        print(site, len(guides), "guides ->", os.path.relpath(dest, ROOT))
