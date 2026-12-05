import json
import tempfile
import tomllib
import unittest
from pathlib import Path

from routing_engine.bfs import bfs, minimum_transfers
from routing_engine.dfs import bounded_dfs
from routing_engine.dijkstra import dijkstra
from routing_engine.graph import load_graph

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "data/sample_graph.json"


class GraphTests(unittest.TestCase):
    def test_parallel_edges_and_direction(self):
        graph = load_graph(SAMPLE)
        self.assertEqual(
            [(edge.id, edge.distance_m) for edge in graph.outgoing["A"]
             if edge.to_stop_id == "B"],
            [("l0", 100), ("c0", 180)],
        )
        self.assertEqual(graph.outgoing["C"], ())
        self.assertEqual(graph.outgoing["Z"], ())

    def test_repeated_occurrences_preserve_segment_indices(self):
        graph = load_graph(SAMPLE)
        self.assertEqual(graph.patterns["p-loop"], ("loop", ("A", "B", "D", "B")))
        self.assertEqual(graph.outgoing["B"][0].from_index, 1)
        self.assertEqual(graph.outgoing["D"][0].from_index, 2)
        self.assertEqual(graph.outgoing["D"][0].to_stop_id, "B")

    def test_invalid_graphs(self):
        cases = [
            ("schema_version", lambda data: data.update(schema_version=True)),
            ("duplicate ID", lambda data: data["edges"].append(data["edges"][0])),
            ("distance_m", lambda data: data["edges"][0].update(distance_m=-1)),
            ("distance_m", lambda data: data["edges"][0].update(distance_m=True)),
            ("distance_m", lambda data: data["edges"][0].update(distance_m=1.5)),
            ("unknown stop", lambda data: data["patterns"][0]["stop_ids"].append("?")),
            ("unknown service", lambda data: data["patterns"][0].update(service_id="?")),
            ("unknown pattern", lambda data: data["edges"][0].update(pattern_id="?")),
            ("invalid from_index", lambda data: data["edges"][0].update(from_index=3)),
            ("duplicate segment", lambda data: data["edges"][1].update(from_index=0)),
            ("missing edge", lambda data: data["edges"].pop()),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "graph.json"
            for message, mutate in cases:
                with self.subTest(message=message):
                    data = json.loads(SAMPLE.read_text(encoding="utf-8"))
                    mutate(data)
                    path.write_text(json.dumps(data), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, message):
                        load_graph(path)

    def test_routing_interfaces_are_importable_placeholders(self):
        graph = load_graph(SAMPLE)
        for algorithm in (dijkstra, bfs, minimum_transfers, bounded_dfs):
            with self.subTest(algorithm=algorithm.__name__):
                limits = (
                    dict(max_hops=4, max_paths=5, max_expansions=20)
                    if algorithm is bounded_dfs else {}
                )
                with self.assertRaises(NotImplementedError):
                    algorithm(graph, "A", "C", trace=None, **limits)

    def test_scaffold_layout_and_metadata(self):
        expected_files = """
        .gitignore AGENTS.md README.md pyproject.toml data/sample_graph.json
        preprocessing/__init__.py preprocessing/README.md
        routing_engine/__init__.py routing_engine/graph.py routing_engine/dijkstra.py
        routing_engine/bfs.py routing_engine/dfs.py routing_engine/README.md
        backend/README.md frontend/index.html frontend/README.md tests/test_graph.py
        docs/graph_schema.md docs/api_contract.md docs/trace_format.md
        docs/acceptance.md docs/team_responsibilities.md
        """.split()
        for path in expected_files:
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
        for path in ("data/raw", "data/processed", "frontend/css", "frontend/js"):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_dir())
        with (ROOT / "pyproject.toml").open("rb") as metadata:
            self.assertEqual(tomllib.load(metadata)["project"]["dependencies"], [])
