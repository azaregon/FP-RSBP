import argparse
from rdflib import Graph, Namespace

BASE = "https://informatika.its.ac.id/ontology/study-path#"
SP = Namespace(BASE)


def local_name(uri):
    return str(uri).split("#")[-1]


def get_code(graph, course):
    values = list(graph.objects(course, SP.courseCode))
    return str(values[0]) if values else local_name(course).removeprefix("Course_")


def get_name(graph, resource):
    values = list(graph.objects(resource, SP.courseName)) or list(graph.objects(resource, SP.professionName)) or list(graph.objects(resource, SP.prefLabel))
    return str(values[0]) if values else local_name(resource)


def print_heading(title):
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def prerequisite_closure(graph, course):
    prereq_iris = set(graph.objects(course, SP.hasPrerequisite))
    result = set(prereq_iris)
    while prereq_iris:
        parent = prereq_iris.pop()
        for prerequisite in graph.objects(parent, SP.hasPrerequisite):
            if prerequisite not in result:
                result.add(prerequisite)
                prereq_iris.add(prerequisite)
    return sorted(result, key=lambda item: get_code(graph, item))


def courses_for_missing_skills(graph, missing_skills, passed_codes):
    recommendations = set()
    for course in graph.subjects(SP.teachesSkill, None):
        code = get_code(graph, course)
        if code in passed_codes:
            continue
        taught = set(graph.objects(course, SP.teachesSkill))
        if taught & missing_skills:
            recommendations.add(course)
    return sorted(recommendations, key=lambda item: get_code(graph, item))


def run_consistency_summary(graph):
    cycle_rows = list(graph.query("""
        PREFIX sp: <https://informatika.its.ac.id/ontology/study-path#>
        SELECT DISTINCT ?course WHERE { ?course sp:prerequisiteOf+ ?course }
    """))

    missing_coverage = list(graph.query("""
        PREFIX sp: <https://informatika.its.ac.id/ontology/study-path#>
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        SELECT ?course WHERE {
          ?course a/rdfs:subClassOf* sp:Course .
          FILTER(!EXISTS { ?course sp:teachesSkill ?skill }
              || !EXISTS { ?course sp:covers ?topic })
        }
    """))

    invalid_skills = list(graph.query("""
        PREFIX sp: <https://informatika.its.ac.id/ontology/study-path#>
        SELECT ?skill WHERE {
          ?skill a sp:Skill .
          FILTER(!EXISTS { ?skill sp:partOf ?topic }
              || !EXISTS { ?skill sp:escoUri ?uri })
        }
    """))

    print(f"Prerequisite cycles: {len(cycle_rows)}")
    print(f"Courses missing skill/topic coverage: {len(missing_coverage)}")
    print(f"Skills missing topic/ESCO URI: {len(invalid_skills)}")


def main():
    parser = argparse.ArgumentParser(description="Demonstrate OWL ontology scenarios with RDF/SPARQL")
    parser.add_argument("--ontology", default="v2/ontology/study_path.ttl")
    parser.add_argument("--profession", default="Data Scientist")
    parser.add_argument("--passed", default="EF234101,EF234103,EF234104")
    parser.add_argument("--failed-course", default="EF234104")
    args = parser.parse_args()

    graph = Graph()
    graph.parse(args.ontology, format="turtle")
    passed_codes = {code.strip() for code in args.passed.split(",") if code.strip()}

    print_heading("ONTOLOGY LOADED")
    print(f"File: {args.ontology}")
    print(f"RDF triples: {len(graph)}")

    run_consistency_summary(graph)

    # Find the selected profession by its literal name.
    profession = None
    for candidate in graph.subjects(SP.professionName, None):
        if str(graph.value(candidate, SP.professionName)) == args.profession:
            profession = candidate
            break

    print_heading("SCENARIO 1: Courses for a target profession")
    if profession is None:
        print(f"Profession not found: {args.profession}")
    else:
        required_skills = set(graph.subjects(SP.requiredFor, profession))
        target_courses = set()
        for course in graph.subjects(SP.teachesSkill, None):
            if set(graph.objects(course, SP.teachesSkill)) & required_skills:
                target_courses.add(course)

        closure = set(target_courses)
        for course in target_courses:
            closure.update(prerequisite_closure(graph, course))

        print(f"Target profession: {args.profession}")
        print(f"Required skills: {len(required_skills)}")
        print(f"Courses teaching required skills: {len(target_courses)}")
        print(f"Courses including prerequisite closure: {len(closure)}")
        for course in sorted(closure, key=lambda item: get_code(graph, item)):
            print(f"- {get_code(graph, course)} | {get_name(graph, course)}")

    print_heading("SCENARIO 2: Skill gap for a student")
    print("Assumed passed course codes: " + ", ".join(sorted(passed_codes)))

    if profession is not None:
        required_skills = set(graph.subjects(SP.requiredFor, profession))
        passed_skills = set()
        for code in passed_codes:
            course = SP[f"Course_{code}"]
            passed_skills.update(graph.objects(course, SP.teachesSkill))

        missing_skills = required_skills - passed_skills
        print(f"Missing skills: {len(missing_skills)}")
        for skill in sorted(missing_skills, key=lambda item: get_name(graph, item)):
            print(f"- {get_name(graph, skill)}")

        print("\nRecommended courses:")
        recommendations = courses_for_missing_skills(graph, missing_skills, passed_codes)
        for course in recommendations:
            taught_missing = set(graph.objects(course, SP.teachesSkill)) & missing_skills
            skill_names = ", ".join(sorted(get_name(graph, skill) for skill in taught_missing))
            print(f"- {get_code(graph, course)} | {get_name(graph, course)} | closes: {skill_names}")

    print_heading("SCENARIO 3: What-if course failure")
    failed_course = SP[f"Course_{args.failed_course}"]
    downstream = set(graph.subjects(SP.hasPrerequisite, failed_course))

    # Transitive traversal through inverse prerequisite relationships.
    frontier = set(downstream)
    while frontier:
        course = frontier.pop()
        direct_dependents = set(graph.subjects(SP.hasPrerequisite, course))
        for dependent in direct_dependents:
            if dependent not in downstream:
                downstream.add(dependent)
                frontier.add(dependent)

    print(f"Failed course: {args.failed_course} | {get_name(graph, failed_course)}")
    print(f"Potentially blocked downstream courses: {len(downstream)}")
    for course in sorted(downstream, key=lambda item: get_code(graph, item)):
        print(f"- {get_code(graph, course)} | {get_name(graph, course)}")


if __name__ == "__main__":
    main()
