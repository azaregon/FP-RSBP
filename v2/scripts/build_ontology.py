import csv
from rdflib import Graph, Namespace, Literal, BNode, URIRef
from rdflib.namespace import RDF, RDFS, OWL, XSD

BASE = "https://informatika.its.ac.id/ontology/study-path#"
SP = Namespace(BASE)

def read_csv(name):
    with open(f"v2/import/{name}", "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

g = Graph()
g.bind("", SP)
g.bind("owl", OWL)
g.bind("rdf", RDF)
g.bind("rdfs", RDFS)
g.bind("xsd", XSD)

# Ontology header
ont_uri = URIRef(BASE[:-1])
g.add((ont_uri, RDF.type, OWL.Ontology))
g.add((ont_uri, RDFS.label, Literal("ITS Informatics Study Path Planner Ontology", lang="en")))
g.add((ont_uri, RDFS.comment, Literal(
    "OWL 2 ontology (TBox + ABox) for the Bachelor of Informatics Curriculum 2023 at ITS, "
    "aligned with ESCO v1.2.1 skills, lab topics, and target professions.", lang="en"
)))
g.add((ont_uri, OWL.versionInfo, Literal("2.0.0")))

# Classes
classes = {
    "Course": "Academic Course",
    "CoreCourse": "Core Compulsory Course",
    "Elective": "Elective Course",
    "Skill": "Competency or Skill (ESCO v1.2.1)",
    "Topic": "Knowledge Topic / Laboratory Area",
    "Profession": "Target Profession / Occupation",
}
for cname, label in classes.items():
    c = SP[cname]
    g.add((c, RDF.type, OWL.Class))
    g.add((c, RDFS.label, Literal(label, lang="en")))

g.add((SP.CoreCourse, RDFS.subClassOf, SP.Course))
g.add((SP.Elective, RDFS.subClassOf, SP.Course))
g.add((SP.CoreCourse, OWL.disjointWith, SP.Elective))

# Pairwise disjointness for top-level classes
top_classes = [SP.Course, SP.Skill, SP.Topic, SP.Profession]
for i in range(len(top_classes)):
    for j in range(i + 1, len(top_classes)):
        g.add((top_classes[i], OWL.disjointWith, top_classes[j]))

# Object Properties
obj_props = [
    ("prerequisiteOf", "prerequisite of", SP.Course, SP.Course, True),
    ("hasPrerequisite", "has prerequisite", SP.Course, SP.Course, True),
    ("covers", "covers topic", SP.Course, SP.Topic, False),
    ("teachesSkill", "teaches skill", SP.Course, SP.Skill, False),
    ("partOf", "part of topic", SP.Skill, SP.Topic, False),
    ("requiredFor", "required for profession", SP.Skill, SP.Profession, False),
    ("subTopicOf", "sub-topic of", SP.Topic, SP.Topic, True),
]
for pname, label, dom, rng, is_trans in obj_props:
    p = SP[pname]
    g.add((p, RDF.type, OWL.ObjectProperty))
    if is_trans:
        g.add((p, RDF.type, OWL.TransitiveProperty))
    g.add((p, RDFS.label, Literal(label, lang="en")))
    g.add((p, RDFS.domain, dom))
    g.add((p, RDFS.range, rng))

g.add((SP.hasPrerequisite, OWL.inverseOf, SP.prerequisiteOf))

# Data Properties
data_props = [
    ("courseCode", "course code", SP.Course, XSD.string),
    ("courseName", "course name", SP.Course, XSD.string),
    ("credits", "credit points (SKS)", SP.Course, XSD.integer),
    ("semester", "recommended semester", SP.Course, XSD.integer),
    ("minSemester", "minimum required semester", SP.Course, XSD.integer),
    ("minCredits", "minimum required credits", SP.Course, XSD.integer),
    ("skillId", "skill identifier", SP.Skill, XSD.string),
    ("prefLabel", "preferred label", SP.Skill, XSD.string),
    ("altLabel", "alternative labels", SP.Skill, XSD.string),
    ("escoUri", "ESCO v1.2.1 URI", SP.Skill, XSD.anyURI),
    ("topicId", "topic identifier", SP.Topic, XSD.string),
    ("topicName", "topic name", SP.Topic, XSD.string),
    ("professionId", "profession identifier", SP.Profession, XSD.string),
    ("professionName", "profession name", SP.Profession, XSD.string),
    ("escoCode", "ESCO occupation code", SP.Profession, XSD.string),
]
for pname, label, dom, rng in data_props:
    p = SP[pname]
    g.add((p, RDF.type, OWL.DatatypeProperty))
    g.add((p, RDFS.label, Literal(label, lang="en")))
    g.add((p, RDFS.domain, dom))
    g.add((p, RDFS.range, rng))

# OWL Class Restrictions (TBox axioms)
def add_some_restriction(cls, prop, target):
    r = BNode()
    g.add((r, RDF.type, OWL.Restriction))
    g.add((r, OWL.onProperty, prop))
    g.add((r, OWL.someValuesFrom, target))
    g.add((cls, RDFS.subClassOf, r))

def add_exact_card_restriction(cls, prop, target, card):
    r = BNode()
    g.add((r, RDF.type, OWL.Restriction))
    g.add((r, OWL.onProperty, prop))
    g.add((r, OWL.qualifiedCardinality, Literal(card, datatype=XSD.nonNegativeInteger)))
    g.add((r, OWL.onClass, target))
    g.add((cls, RDFS.subClassOf, r))

add_some_restriction(SP.Course, SP.covers, SP.Topic)
add_some_restriction(SP.Course, SP.teachesSkill, SP.Skill)
add_exact_card_restriction(SP.Skill, SP.partOf, SP.Topic, 1)

# ABox Individuals
# 1. Topics
for r in read_csv("topics.csv"):
    t = SP[f"Topic_{r['id']}"]
    g.add((t, RDF.type, SP.Topic))
    g.add((t, RDF.type, OWL.NamedIndividual))
    g.add((t, RDFS.label, Literal(r["name"], lang="en")))
    g.add((t, SP.topicId, Literal(r["id"], datatype=XSD.string)))
    g.add((t, SP.topicName, Literal(r["name"], datatype=XSD.string)))
    if r["parent_topic"].strip():
        g.add((t, SP.subTopicOf, SP[f"Topic_{r['parent_topic'].strip()}"]))

# 2. Courses
for r in read_csv("courses.csv"):
    c = SP[f"Course_{r['code']}"]
    cls = SP.CoreCourse if r["type"] == "core" else SP.Elective
    g.add((c, RDF.type, cls))
    g.add((c, RDF.type, OWL.NamedIndividual))
    g.add((c, RDFS.label, Literal(f"{r['code']} - {r['name']}", lang="en")))
    g.add((c, SP.courseCode, Literal(r["code"], datatype=XSD.string)))
    g.add((c, SP.courseName, Literal(r["name"], datatype=XSD.string)))
    g.add((c, SP.credits, Literal(int(r["credits"]), datatype=XSD.integer)))
    g.add((c, SP.semester, Literal(int(r["semester"]), datatype=XSD.integer)))
    if int(r["min_semester"]) > 0:
        g.add((c, SP.minSemester, Literal(int(r["min_semester"]), datatype=XSD.integer)))
    if int(r["min_credits"]) > 0:
        g.add((c, SP.minCredits, Literal(int(r["min_credits"]), datatype=XSD.integer)))

# 3. Skills
for r in read_csv("skills.csv"):
    s = SP[f"Skill_{r['id']}"]
    g.add((s, RDF.type, SP.Skill))
    g.add((s, RDF.type, OWL.NamedIndividual))
    g.add((s, RDFS.label, Literal(r["pref_label"], lang="en")))
    g.add((s, SP.skillId, Literal(r["id"], datatype=XSD.string)))
    g.add((s, SP.prefLabel, Literal(r["pref_label"], datatype=XSD.string)))
    if r["alt_labels"].strip():
        g.add((s, SP.altLabel, Literal(r["alt_labels"], datatype=XSD.string)))
    g.add((s, SP.escoUri, Literal(r["esco_uri"], datatype=XSD.anyURI)))
    g.add((s, SP.partOf, SP[f"Topic_{r['topic_id']}"]))

# 4. Professions
for r in read_csv("professions.csv"):
    p = SP[f"Profession_{r['id']}"]
    g.add((p, RDF.type, SP.Profession))
    g.add((p, RDF.type, OWL.NamedIndividual))
    g.add((p, RDFS.label, Literal(r["name"], lang="en")))
    g.add((p, SP.professionId, Literal(r["id"], datatype=XSD.string)))
    g.add((p, SP.professionName, Literal(r["name"], datatype=XSD.string)))
    g.add((p, SP.escoCode, Literal(r["esco_code"], datatype=XSD.string)))

# 5. Object Property Assertions
for r in read_csv("prerequisites.csv"):
    pre = SP[f"Course_{r['prereq_code']}"]
    crs = SP[f"Course_{r['course_code']}"]
    g.add((pre, SP.prerequisiteOf, crs))
    g.add((crs, SP.hasPrerequisite, pre))

for r in read_csv("course_topics.csv"):
    g.add((SP[f"Course_{r['course_code']}"], SP.covers, SP[f"Topic_{r['topic_id']}"]))

for r in read_csv("teaches_skill.csv"):
    g.add((SP[f"Course_{r['course_code']}"], SP.teachesSkill, SP[f"Skill_{r['skill_id']}"]))

for r in read_csv("required_for.csv"):
    g.add((SP[f"Skill_{r['skill_id']}"], SP.requiredFor, SP[f"Profession_{r['profession_id']}"]))

g.serialize("v2/ontology/study_path.owl", format="xml")
g.serialize("v2/ontology/study_path.ttl", format="turtle")
print(f"Serialized {len(g)} RDF triples to v2/ontology/study_path.owl and study_path.ttl")
