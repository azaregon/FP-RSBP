"""Neo4j Cypher Q1-Q6 & GDS Analytics Client (Layer 2).

Runs live Cypher queries and Neo4j GDS (`gds.dag.longestPath`, `gds.betweenness`)
when `NEO4J_ENABLED=true` and Bolt is reachable. Automatically falls back to the
in-memory `CatalogRepository` graph analytics when offline so development and
automated evaluation never block on a running Neo4j container.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass

from app.config import settings
from app.repositories.catalog import CatalogRepository

logger = logging.getLogger(__name__)

Q1_PROFESSION_CLOSURE = (
    "MATCH (j:Profession {id: $prof_id})<-[:REQUIRED_FOR]-(:Skill)<-[:TEACHES_SKILL]-(c:Course) "
    "MATCH (pre:Course)-[:PREREQUISITE_OF*0..]->(c) "
    "RETURN DISTINCT pre.code AS code"
)

Q2_EARLIEST_CYPHER = (
    "MATCH path = (root:Course)-[:PREREQUISITE_OF*0..]->(c:Course) "
    "WHERE NOT ()-[:PREREQUISITE_OF]->(root) "
    "RETURN c.code AS code, max(length(path)) + 1 AS earliest_semester"
)

Q2_EARLIEST_GDS = (
    "CALL gds.dag.longestPath.stream('prereq_dag') "
    "YIELD targetNode, totalCost "
    "WITH gds.util.asNode(targetNode) AS c, toInteger(totalCost) + 1 AS earliest_semester "
    "RETURN c.code AS code, max(earliest_semester) AS earliest_semester"
)

Q5_BOTTLENECK_CYPHER = (
    "MATCH (c:Course) "
    "OPTIONAL MATCH (c)-[:PREREQUISITE_OF*1..]->(d:Course) "
    "RETURN c.code AS code, count(DISTINCT d) AS downstream_count"
)

Q5_WHAT_IF_CHAINS = (
    "MATCH (f:Course {code: $failed_code})-[path:PREREQUISITE_OF*1..]->(d:Course) "
    "RETURN d.code AS blocked_code, [n IN nodes(path) | n.code] AS chain "
    "ORDER BY length(path), blocked_code"
)

Q6_TOPIC_TRAVERSAL = (
    "MATCH (root:Topic {id: $topic_id}) "
    "OPTIONAL MATCH (sub:Topic)-[:IS_A*0..]->(root) "
    "RETURN DISTINCT coalesce(sub.id, root.id) AS topic_id"
)


@dataclass
class GraphAnalyticsSnapshot:
    source: str  # "neo4j-gds", "neo4j-cypher", or "in-memory-dag"
    earliest_semester: dict[str, int]
    downstream_counts: dict[str, int]
    queries_used: list[str]


class Neo4jReasoningClient:
    """Layer 2 Neo4j & GDS adapter with graceful in-memory DAG fallback."""

    def __init__(self, catalog: CatalogRepository) -> None:
        self.catalog = catalog
        self._driver = None
        self._gds_available = False
        self._analytics_cache: GraphAnalyticsSnapshot | None = None

        if settings.neo4j_enabled:
            self._connect()

    def _connect(self) -> None:  # pragma: no cover - requires live Neo4j
        try:
            from neo4j import GraphDatabase

            driver = GraphDatabase.driver(
                settings.neo4j_uri,
                auth=(settings.neo4j_user, settings.neo4j_password),
            )
            driver.verify_connectivity()
            self._driver = driver
            self._gds_available = self._probe_gds()
            logger.info(
                "Connected Neo4jReasoningClient to %s (GDS=%s)",
                settings.neo4j_uri,
                self._gds_available,
            )
        except Exception as exc:
            logger.warning("Neo4j unavailable (%s); using in-memory DAG analytics.", exc)
            self._driver = None
            self._gds_available = False

    def _probe_gds(self) -> bool:  # pragma: no cover - requires live Neo4j
        if self._driver is None:
            return False
        try:
            with self._driver.session() as session:
                session.run("RETURN gds.version() AS v").single()
            return True
        except Exception:
            return False

    @property
    def is_connected(self) -> bool:
        return self._driver is not None

    @property
    def gds_available(self) -> bool:
        return self._gds_available

    def get_analytics(self) -> GraphAnalyticsSnapshot:
        """Compute (or return cached) earliest_semester (Q2/GDS) & bottleneck reach (Q5)."""
        if self._analytics_cache is not None:
            return self._analytics_cache

        if self._driver is not None:  # pragma: no cover - requires live Neo4j
            try:
                with self._driver.session() as session:
                    if self._gds_available:
                        session.run("CALL gds.graph.drop('prereq_dag', false)")
                        session.run(
                            "CALL gds.graph.project('prereq_dag', 'Course', 'PREREQUISITE_OF')"
                        )
                        rows = session.run(Q2_EARLIEST_GDS).data()
                        earliest = {r["code"]: int(r["earliest_semester"]) for r in rows}
                        # Ensure roots without outgoing paths default to 1
                        for c in self.catalog.courses:
                            earliest.setdefault(c, 1)
                        source = "neo4j-gds"
                        q_list = [Q2_EARLIEST_GDS, Q5_BOTTLENECK_CYPHER]
                    else:
                        rows = session.run(Q2_EARLIEST_CYPHER).data()
                        earliest = {r["code"]: int(r["earliest_semester"]) for r in rows}
                        source = "neo4j-cypher"
                        q_list = [Q2_EARLIEST_CYPHER, Q5_BOTTLENECK_CYPHER]

                    b_rows = session.run(Q5_BOTTLENECK_CYPHER).data()
                    downstream = {r["code"]: int(r["downstream_count"]) for r in b_rows}
                    self._analytics_cache = GraphAnalyticsSnapshot(
                        source=source,
                        earliest_semester=earliest,
                        downstream_counts=downstream,
                        queries_used=q_list,
                    )
                    return self._analytics_cache
            except Exception as exc:
                logger.warning("Neo4j analytics query failed (%s); falling back.", exc)

        # In-memory DAG fallback matching Q2 & Q5 identically
        earliest = {code: c.earliest_semester for code, c in self.catalog.courses.items()}
        downstream = {code: c.downstream_count for code, c in self.catalog.courses.items()}
        self._analytics_cache = GraphAnalyticsSnapshot(
            source="in-memory-dag",
            earliest_semester=earliest,
            downstream_counts=downstream,
            queries_used=[Q2_EARLIEST_CYPHER, Q5_BOTTLENECK_CYPHER],
        )
        return self._analytics_cache

    def get_profession_closure(self, profession_id: str) -> list[str]:
        """Q1: Return full prerequisite closure for all courses teaching a profession's skills."""
        if self._driver is not None:  # pragma: no cover - requires live Neo4j
            try:
                with self._driver.session() as session:
                    rows = session.run(Q1_PROFESSION_CLOSURE, prof_id=profession_id).data()
                    return sorted({r["code"] for r in rows})
            except Exception:
                pass

        closure: set[str] = set()
        for req in self.catalog.required_by_profession.get(profession_id, []):
            for t_edge in self.catalog.teaches_by_skill.get(req.skill_id, []):
                closure.add(t_edge.course_code)
                closure.update(self.catalog.get_transitive_prereqs(t_edge.course_code))
        return sorted(closure)

    def get_downstream_chains(self, failed_code: str) -> list[list[str]]:
        """Q5-B: Shortest causal prerequisite chains from failed_code to downstream courses."""
        if self._driver is not None:  # pragma: no cover - requires live Neo4j
            try:
                with self._driver.session() as session:
                    rows = session.run(Q5_WHAT_IF_CHAINS, failed_code=failed_code).data()
                    seen: dict[str, list[str]] = {}
                    for r in rows:
                        tgt = r["blocked_code"]
                        if tgt not in seen:
                            seen[tgt] = list(r["chain"])
                    return sorted(seen.values(), key=lambda p: (len(p), p[-1]))
            except Exception:
                pass

        return self.catalog.get_downstream_chains(failed_code)

    def close(self) -> None:
        if self._driver is not None:
            self._driver.close()
            self._driver = None
