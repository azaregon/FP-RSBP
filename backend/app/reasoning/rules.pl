% ============================================================================
% Study Path Planner — SWI-Prolog First-Order Logic Inference Rules (Layer 2)
% Matches PRD Section 7.2 & Proposal Slide 11
% ============================================================================

:- use_module(library(http/json)).
:- use_module(library(lists)).

:- dynamic course/1.
:- dynamic prereq/2.
:- dynamic cnf_clause/3.
:- dynamic teaches/3.
:- dynamic required_for/3.
:- dynamic passed/3.
:- dynamic failed/2.

% Grade hierarchy (ITS Kurikulum 2023)
grade_rank('A',  40).
grade_rank('AB', 35).
grade_rank('B',  30).
grade_rank('BC', 25).
grade_rank('C',  20).
grade_rank('D',  10).
grade_rank('E',   0).

pass_ok(G, PassMin)  :- grade_rank(G, R), grade_rank(PassMin, M), R >= M.
grade_ok(G, SkillMin) :- grade_rank(G, R), grade_rank(SkillMin, M), R >= M.

% 1. Mastered skill inference: passed course with grade >= SkillMin (default B)
has_skill(S, K, SkillMin) :-
    passed(S, C, G),
    grade_ok(G, SkillMin),
    teaches(C, K, _Level).

has_skill_evidence(S, K, C, G, SkillMin) :-
    passed(S, C, G),
    grade_ok(G, SkillMin),
    teaches(C, K, _Level).

% 2. Weak skill flag: passed (>= PassMin) but below mastery (< SkillMin)
weak_skill(S, K, C, G, PassMin, SkillMin) :-
    passed(S, C, G),
    pass_ok(G, PassMin),
    \+ grade_ok(G, SkillMin),
    teaches(C, K, _Level),
    \+ has_skill(S, K, SkillMin).

% 3. Prerequisite eligibility over SymPy-normalized CNF clauses
clause_satisfied(S, OrList, PassMin) :-
    member(P, OrList),
    passed(S, P, G),
    pass_ok(G, PassMin).

eligible(S, C, PassMin) :-
    course(C),
    \+ (passed(S, C, G), pass_ok(G, PassMin)),
    \+ (cnf_clause(C, _, OrList), \+ clause_satisfied(S, OrList, PassMin)).

% 4. Career skill gap
gap(S, J, K, SkillMin) :-
    required_for(K, J, _Weight),
    \+ has_skill(S, K, SkillMin).

% 5. Candidate course recommendation
recommend(S, J, C, K, PassMin, SkillMin) :-
    gap(S, J, K, SkillMin),
    teaches(C, K, _Level),
    \+ (passed(S, C, G), pass_ok(G, PassMin)).

% 6. Transitive prerequisite closure & failure blocking
prereq_plus(X, Y) :-
    prereq(X, Y).
prereq_plus(X, Z) :-
    prereq(X, Y),
    prereq_plus(Y, Z).

blocked(S, F, C) :-
    failed(S, F),
    prereq_plus(F, C).

% ----------------------------------------------------------------------------
% JSON Bridge Entrypoint for Python subprocess invocation
% ----------------------------------------------------------------------------
run_inference_json(Student, Profession, PassMin, SkillMin) :-
    findall(
        json{skill: K, course: C, grade: G},
        has_skill_evidence(Student, K, C, G, SkillMin),
        MasteredRaw
    ),
    sort(MasteredRaw, Mastered),

    findall(
        json{skill: K, course: C, grade: G},
        weak_skill(Student, K, C, G, PassMin, SkillMin),
        WeakRaw
    ),
    sort(WeakRaw, Weak),

    findall(C, eligible(Student, C, PassMin), EligibleRaw),
    sort(EligibleRaw, Eligible),

    (   Profession \== none
    ->  findall(K, gap(Student, Profession, K, SkillMin), GapsRaw),
        sort(GapsRaw, Gaps),
        findall(
            json{course: C, skill: K},
            recommend(Student, Profession, C, K, PassMin, SkillMin),
            RecsRaw
        ),
        sort(RecsRaw, Recs)
    ;   Gaps = [],
        Recs = []
    ),

    findall(
        json{failed: F, blocked: C},
        blocked(Student, F, C),
        BlockedRaw
    ),
    sort(BlockedRaw, Blocked),

    json_write_dict(
        current_output,
        json{
            mastered: Mastered,
            weak: Weak,
            eligible: Eligible,
            gaps: Gaps,
            recommendations: Recs,
            blocked: Blocked
        }
    ),
    nl.
