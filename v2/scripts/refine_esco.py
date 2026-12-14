import json
import time
import requests

REFINEMENTS = [
    ("SK10", "knowledge engineering", ["semantic web", "artificial intelligence", "expert systems", "knowledge representation"]),
    ("SK11", "computer networking", ["computer network", "network protocols", "configure network", "TCP/IP"]),
    ("SK14", "network security", ["network security", "cyber security", "intrusion detection", "firewall"]),
    ("SK16", "digital forensics", ["computer forensics", "digital forensics", "cybercrime", "forensic"]),
    ("SK22", "c_programming", ["C++", "C#", "computer programming", "C (computer programming)"]),
    ("SK24", "mobile_application_development", ["mobile application", "Android", "mobile devices", "software development"]),
    ("SK28", "game_development", ["video games", "computer graphics", "game engine", "Unity"]),
    ("SK31", "requirements_engineering", ["ICT user requirements", "software requirements", "analyse software specifications", "gather requirements"]),
    ("SK34", "it_governance_and_audit", ["ICT security", "IT governance", "audit", "COBIT"]),
]

with open("v2/scripts/esco_skills_raw.json", "r", encoding="utf-8") as f:
    raw = json.load(f)
by_id = {x["id"]: x for x in raw}

for sid, _, queries in REFINEMENTS:
    print(f"\n=== {sid} ===")
    for q in queries:
        r = requests.get("https://ec.europa.eu/esco/api/search", params={"language": "en", "type": "skill", "text": q, "limit": 5, "selectedVersion": "v1.2.1"}, timeout=15)
        if r.ok:
            for hit in r.json().get("_embedded", {}).get("results", []):
                print(f"  [{q}] -> {hit.get('title')} | {hit.get('uri')}")
        time.sleep(0.1)
