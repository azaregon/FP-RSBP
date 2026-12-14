import csv
import json
import requests

with open("v2/scripts/esco_skills_raw.json", "r", encoding="utf-8") as f:
    raw = json.load(f)

OVERRIDES = {
    "SK10": ("principles of artificial intelligence", "http://data.europa.eu/esco/skill/e465a154-93f7-4973-9ce1-31659fe16dd2"),
    "SK11": ("design computer network", "http://data.europa.eu/esco/skill/2164e860-7f20-48bc-b98c-5d9f8a561550"),
    "SK14": ("ICT network security risks", "http://data.europa.eu/esco/skill/2ddb1226-1117-4eb4-ae65-3a2f5a5a3c80"),
    "SK16": ("computer forensics", "http://data.europa.eu/esco/skill/118a9b27-1c5a-4214-b685-1a4d9e6365ea"),
    "SK22": ("C++", "http://data.europa.eu/esco/skill/b633eb55-8f1f-4ae6-ab4c-2022ffe2cb7f"),
    "SK24": ("mobile device software frameworks", "http://data.europa.eu/esco/skill/b8c01891-e3df-4a4b-948d-95b45e1788f5"),
    "SK28": ("digital game creation systems", "http://data.europa.eu/esco/skill/966f2fd3-3de6-42da-b87c-da924c6d7960"),
    "SK31": ("analyse software specifications", "http://data.europa.eu/esco/skill/f28617ad-afdd-4041-814c-216153a38998"),
    "SK34": ("control objectives for information and related technology", "http://data.europa.eu/esco/skill/9bb7a97a-1a16-431e-8ea6-ad0f9f59aa0a"),
}

EXTRA = [
    ("SK36", "professional_communication", "communication", "GENERAL"),
    ("SK37", "professional_ethics", "ICT code of ethics", "GENERAL"),
    ("SK38", "project_management", "ICT project management", "SOFT"),
]

for item in raw:
    if item["id"] in OVERRIDES:
        pref, uri = OVERRIDES[item["id"]]
        item["pref_label"] = pref
        item["esco_uri"] = uri
        try:
            det = requests.get("https://ec.europa.eu/esco/api/resource/skill", params={"uri": uri, "language": "en"}, timeout=15)
            if det.ok:
                djson = det.json()
                item["pref_label"] = djson.get("preferredLabel", {}).get("en", pref)
                alts = djson.get("alternativeLabel", {}).get("en", [])
                if isinstance(alts, list):
                    item["alt_labels"] = "; ".join(alts[:5])
        except Exception:
            pass

for sid, name, query, topic in EXTRA:
    r = requests.get("https://ec.europa.eu/esco/api/search", params={"language": "en", "type": "skill", "text": query, "limit": 1, "selectedVersion": "v1.2.1"}, timeout=15)
    hits = r.json().get("_embedded", {}).get("results", []) if r.ok else []
    uri = hits[0]["uri"] if hits else ""
    pref = hits[0]["title"] if hits else query
    alt = ""
    if uri:
        det = requests.get("https://ec.europa.eu/esco/api/resource/skill", params={"uri": uri, "language": "en"}, timeout=15)
        if det.ok:
            djson = det.json()
            pref = djson.get("preferredLabel", {}).get("en", pref)
            alts = djson.get("alternativeLabel", {}).get("en", [])
            if isinstance(alts, list):
                alt = "; ".join(alts[:5])
    raw.append({"id": sid, "name": name, "pref_label": pref, "alt_labels": alt, "esco_uri": uri, "topic_id": topic})

with open("v2/import/skills.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id", "name", "pref_label", "alt_labels", "esco_uri", "topic_id"])
    w.writeheader()
    w.writerows(raw)

print(f"Wrote {len(raw)} skills to v2/import/skills.csv")
