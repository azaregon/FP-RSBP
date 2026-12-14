"""Layer 2 Hybrid Reasoning Engine (Bara Semangat R. — 5025241144).

Combines:
- Neo4j Cypher Q1-Q6 & GDS analytics (`neo4j_client.py`)
- SymPy Boolean Prerequisite CNF parser (`prereq_cnf.py`)
- SWI-Prolog FOL Inference Rules (`rules.pl` + `prolog_engine.py`)
- Z3 MaxSMT Semester Packer + Unsat Core (`planner_z3.py`)
- Deterministic Greedy Topological Fallback (`planner_greedy.py`)
- Unified `HybridReasoningEngine` (`engine.py`) implementing `ReasoningProvider`
"""

from app.reasoning.engine import HybridReasoningEngine

__all__ = ["HybridReasoningEngine"]
