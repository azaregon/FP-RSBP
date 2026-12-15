"""SymPy Boolean Prerequisite Parser & CNF Normalizer (Layer 2).

Implements PRD Section 7.3: parses compound prerequisite expressions
(e.g., `EF234101 & (EF234202 | EF234203)` or `A AND (B OR C)`) into
normalized Conjunctive Normal Form (CNF) clauses `list[list[str]]`
consumed identically by SWI-Prolog (`cnf_clause/3`) and Z3 (`Or(...)`).
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from sympy import Symbol
from sympy.logic.boolalg import And, Or, to_cnf
from sympy.parsing.sympy_parser import parse_expr

from app.repositories.catalog import CatalogRepository

# Strict whitelist for safe boolean prerequisite expression parsing
_TOKEN_RE = re.compile(r"^[A-Za-z0-9_\s&|()~]+$")
_CODE_RE = re.compile(r"\b[A-Za-z][A-Za-z0-9_]*\b")


@dataclass(frozen=True)
class CourseCNF:
    course_code: str
    clauses: list[list[str]]  # Outer list = AND, inner list = OR
    raw_expr: str | None = None

    def format_cnf(self) -> str:
        if not self.clauses:
            return "TRUE"
        parts: list[str] = []
        for clause in self.clauses:
            if len(clause) == 1:
                parts.append(clause[0])
            else:
                parts.append(f"({' | '.join(clause)})")
        return " & ".join(parts)


def parse_prereq_expr_to_cnf(expr_str: str) -> list[list[str]]:
    """Safely parse a boolean prerequisite expression into normalized CNF clauses.

    Supports both symbolic (`&`, `|`, `~`) and word (`AND`, `OR`) operators.
    Returns deterministic sorted clauses `[[A], [B, C]]` meaning `A AND (B OR C)`.
    """
    cleaned = expr_str.strip()
    if not cleaned:
        return []

    # Normalize common unicode / word boolean operators
    normalized = cleaned.replace("∧", "&").replace("∨", "|").replace("&&", "&").replace("||", "|")
    normalized = re.sub(r"\bAND\b", "&", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"\bOR\b", "|", normalized, flags=re.IGNORECASE)

    if not _TOKEN_RE.match(normalized):
        raise ValueError(f"Unsupported characters in prerequisite expression: {expr_str!r}")

    symbols: dict[str, Symbol] = {}
    for match in _CODE_RE.finditer(normalized):
        name = match.group(0)
        if name not in symbols:
            symbols[name] = Symbol(name)

    if not symbols:
        return []

    expr = parse_expr(normalized, local_dict=symbols, evaluate=False)
    cnf_expr = to_cnf(expr, simplify=True)

    return _extract_cnf_clauses(cnf_expr)


def _extract_cnf_clauses(cnf_expr) -> list[list[str]]:
    """Convert a SymPy CNF expression into sorted list[list[str]] clauses."""
    conjuncts = list(cnf_expr.args) if isinstance(cnf_expr, And) else [cnf_expr]
    clauses: list[list[str]] = []

    for conj in conjuncts:
        if isinstance(conj, Or):
            literals = sorted({str(arg) for arg in conj.args if isinstance(arg, Symbol)})
        elif isinstance(conj, Symbol):
            literals = [str(conj)]
        else:
            # Handle rare simplified tautologies or negated atoms gracefully
            literals = sorted({str(sym) for sym in conj.free_symbols})
        if literals and literals not in clauses:
            clauses.append(literals)

    clauses.sort(key=lambda cl: (len(cl), cl))
    return clauses


def build_catalog_cnf_map(catalog: CatalogRepository) -> dict[str, CourseCNF]:
    """Build normalized SymPy CNF prerequisite clauses for every course in the catalog."""
    result: dict[str, CourseCNF] = {}
    for code, course in sorted(catalog.courses.items()):
        if course.prereq_expr:
            clauses = parse_prereq_expr_to_cnf(course.prereq_expr)
            # Filter out unknown course codes defensively
            valid_clauses = [
                [c for c in cl if c in catalog.courses]
                for cl in clauses
            ]
            valid_clauses = [cl for cl in valid_clauses if cl]
            result[code] = CourseCNF(
                course_code=code,
                clauses=valid_clauses,
                raw_expr=course.prereq_expr,
            )
        else:
            # Conjunction of incoming PREREQUISITE_OF edges from prerequisites.csv
            prereqs = sorted(catalog.prereq_parents.get(code, []))
            if prereqs:
                expr_str = " & ".join(prereqs)
                clauses = parse_prereq_expr_to_cnf(expr_str)
            else:
                expr_str = None
                clauses = []
            result[code] = CourseCNF(
                course_code=code,
                clauses=clauses,
                raw_expr=expr_str,
            )
    return result
