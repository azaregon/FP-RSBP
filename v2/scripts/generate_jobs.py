import csv
import random

random.seed(2026)

PROFESSIONS = {
    "PROF_DS": {
        "titles": [
            "Junior Data Scientist", "Data Scientist", "Machine Learning Engineer",
            "Applied Data Scientist", "Data & Analytics Specialist",
            "AI / ML Data Scientist", "Associate Data Scientist",
            "Business Data Scientist", "NLP Data Scientist", "Senior Data Analyst / DS"
        ],
        "core_skills": ["SK01", "SK04", "SK05", "SK06", "SK08"],
        "opt_skills": ["SK02", "SK03", "SK07", "SK09", "SK23", "SK25", "SK26"],
    },
    "PROF_CS": {
        "titles": [
            "Junior Cybersecurity Analyst", "SOC Analyst L1", "Information Security Analyst",
            "Network Security Engineer", "Application Security Analyst",
            "Digital Forensics Investigator", "Cybersecurity Operations Analyst",
            "IT Security & Risk Analyst", "Cloud Security Analyst", "Threat Intelligence Analyst"
        ],
        "core_skills": ["SK11", "SK13", "SK14", "SK15"],
        "opt_skills": ["SK01", "SK12", "SK16", "SK23", "SK34"],
    },
    "PROF_WD": {
        "titles": [
            "Full Stack Web Developer", "Frontend Web Developer", "Backend Web Developer",
            "Junior Web Engineer", "Software Engineer (Web)",
            "React & Node.js Developer", "Web Application Developer",
            "UI/UX & Frontend Developer", "API & Backend Developer", "Cloud Web Developer"
        ],
        "core_skills": ["SK05", "SK17", "SK18", "SK19"],
        "opt_skills": ["SK01", "SK02", "SK20", "SK21", "SK23", "SK30", "SK35"],
    },
}

COMPANIES = [
    "PT Nusantara Digital (NOT ACTUAL)", "PT Teknologi Cerdas Indonesia (NOT ACTUAL)",
    "PT Siber Aman Sejahtera (NOT ACTUAL)", "PT Karya Data Nusantara (NOT ACTUAL)",
    "PT Solusi Awan Mandiri (NOT ACTUAL)", "PT Inovasi Perangkat Lunak (NOT ACTUAL)",
    "PT Finansial Digital Asia (NOT ACTUAL)", "PT Telekomunikasi Pintar (NOT ACTUAL)",
    "PT E-Commerce Surabaya (NOT ACTUAL)", "PT Analitika Raya (NOT ACTUAL)"
]

LOCATIONS = ["Surabaya, ID", "Jakarta, ID", "Bandung, ID", "Yogyakarta, ID", "Remote (Indonesia)"]

postings = []
req_skills = []
for_prof = []

idx = 1
for prof_id, cfg in PROFESSIONS.items():
    for i, title in enumerate(cfg["titles"]):
        jid = f"JOB_{idx:03d}"
        company = COMPANIES[(idx - 1) % len(COMPANIES)]
        loc = LOCATIONS[(idx - 1) % len(LOCATIONS)]
        day = 1 + ((idx * 3) % 28)
        posted_date = f"2026-11-{day:02d}"
        source_url = f"https://example.invalid/jobs/{jid.lower()}-not-actual"
        postings.append({
            "id": jid,
            "title": f"{title} (NOT ACTUAL)",
            "company": company,
            "source_url": source_url,
            "posted_date": posted_date,
            "location": loc,
            "is_actual": "false",
        })
        for_prof.append({"job_id": jid, "profession_id": prof_id})

        chosen_core = random.sample(cfg["core_skills"], k=min(4, len(cfg["core_skills"])))
        chosen_opt = random.sample(cfg["opt_skills"], k=2)
        for sk in chosen_core:
            req_skills.append({"job_id": jid, "skill_id": sk, "weight": round(random.uniform(0.85, 1.0), 2)})
        for sk in chosen_opt:
            req_skills.append({"job_id": jid, "skill_id": sk, "weight": round(random.uniform(0.60, 0.80), 2)})
        idx += 1

with open("v2/import/job_postings.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id", "title", "company", "source_url", "posted_date", "location", "is_actual"])
    w.writeheader()
    w.writerows(postings)

with open("v2/import/job_requires_skill.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["job_id", "skill_id", "weight"])
    w.writeheader()
    w.writerows(req_skills)

with open("v2/import/job_for_profession.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["job_id", "profession_id"])
    w.writeheader()
    w.writerows(for_prof)

print(f"Generated {len(postings)} job postings, {len(req_skills)} skill edges, {len(for_prof)} profession edges.")
