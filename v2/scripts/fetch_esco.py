import json
import time
import requests

SKILLS_TO_QUERY = [
    ("SK01", "python_programming", "Python (computer programming)", "ALGO"),
    ("SK02", "data_structures_and_algorithms", "algorithms", "ALGO"),
    ("SK03", "linear_algebra", "linear algebra", "MATH"),
    ("SK04", "probability_and_statistics", "statistics", "MATH"),
    ("SK05", "sql_and_database_design", "SQL", "DATA"),
    ("SK06", "machine_learning", "machine learning", "AI"),
    ("SK07", "deep_learning", "deep learning", "AI"),
    ("SK08", "data_mining_and_analytics", "data mining", "DATA"),
    ("SK09", "big_data_processing", "manage big data", "DATA"),
    ("SK10", "knowledge_representation", "knowledge engineering", "AI"),
    ("SK11", "computer_networking", "computer networks", "NETSEC"),
    ("SK12", "operating_systems_security", "operating systems", "ARCH"),
    ("SK13", "information_security_management", "information security", "NETSEC"),
    ("SK14", "network_security", "network security", "NETSEC"),
    ("SK15", "application_security", "application security", "NETSEC"),
    ("SK16", "digital_forensics", "digital forensics", "NETSEC"),
    ("SK17", "web_frontend_development", "HTML", "SOFT"),
    ("SK18", "web_backend_frameworks", "web programming", "SOFT"),
    ("SK19", "object_oriented_design", "object-oriented programming", "SOFT"),
    ("SK20", "software_architecture_and_testing", "software architecture", "SOFT"),
    ("SK21", "ui_ux_design", "user interface design", "SOFT"),
    # New skills for unmapped courses
    ("SK22", "c_programming", "C (computer programming)", "ALGO"),
    ("SK23", "cloud_computing", "cloud computing", "ARCH"),
    ("SK24", "mobile_application_development", "mobile application development", "SOFT"),
    ("SK25", "computer_vision", "computer vision", "AI"),
    ("SK26", "natural_language_processing", "natural language processing", "AI"),
    ("SK27", "computer_graphics_and_3d", "3D modelling", "GAME"),
    ("SK28", "game_development", "develop computer games", "GAME"),
    ("SK29", "internet_of_things", "Internet of Things", "ARCH"),
    ("SK30", "software_testing_and_qa", "software testing", "SOFT"),
    ("SK31", "requirements_engineering", "requirements engineering", "SOFT"),
    ("SK32", "simulation_and_modeling", "simulation software", "MATH"),
    ("SK33", "distributed_systems", "distributed computing", "ARCH"),
    ("SK34", "it_governance_and_audit", "IT auditing", "SOFT"),
    ("SK35", "devops_and_ci_cd", "DevOps", "SOFT"),
]

results = []
for sid, name, query, topic in SKILLS_TO_QUERY:
    url = "https://ec.europa.eu/esco/api/search"
    params = {"language": "en", "type": "skill", "text": query, "limit": 3, "selectedVersion": "v1.2.1"}
    try:
        r = requests.get(url, params=params, timeout=15)
        r.raise_for_status()
        data = r.json()
        hits = data.get("_embedded", {}).get("results", [])
        if hits:
            top = hits[0]
            uri = top.get("uri", "")
            pref = top.get("title", query)
            # Fetch full skill details for altLabels
            alt_labels = []
            try:
                det = requests.get("https://ec.europa.eu/esco/api/resource/skill", params={"uri": uri, "language": "en"}, timeout=15)
                if det.ok:
                    djson = det.json()
                    pref = djson.get("preferredLabel", {}).get("en", pref)
                    alts = djson.get("alternativeLabel", {}).get("en", [])
                    if isinstance(alts, list):
                        alt_labels = alts[:5]
            except Exception:
                pass
            results.append({
                "id": sid, "name": name, "pref_label": pref,
                "alt_labels": "; ".join(alt_labels), "esco_uri": uri, "topic_id": topic
            })
            print(f"{sid} ({query}) -> {pref} | {uri}")
        else:
            print(f"{sid} ({query}) -> NO HIT")
            results.append({"id": sid, "name": name, "pref_label": query, "alt_labels": "", "esco_uri": "", "topic_id": topic})
    except Exception as e:
        print(f"{sid} ({query}) -> ERROR: {e}")
        results.append({"id": sid, "name": name, "pref_label": query, "alt_labels": "", "esco_uri": "", "topic_id": topic})
    time.sleep(0.15)

with open("v2/scripts/esco_skills_raw.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
print("Saved v2/scripts/esco_skills_raw.json")
