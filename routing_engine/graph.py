"""Load the v1 graph and index outgoing directed edges by physical stop."""

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Edge:
    id: str
    pattern_id: str
    from_index: int
    from_stop_id: str
    to_stop_id: str
    distance_m: int


@dataclass(slots=True)
class Graph:
    stops: dict[str, str]
    services: dict[str, str]
    patterns: dict[str, tuple[str, tuple[str, ...]]]
    outgoing: dict[str, tuple[Edge, ...]]


def _string(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a nonblank string")
    return value


def _records(document: dict, collection: str) -> dict[str, dict]:
    rows = document.get(collection)
    if not isinstance(rows, list):
        raise ValueError(f"{collection} must be an array")
    indexed = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError(f"{collection} entries must be objects")
        row_id = _string(row.get("id"), f"{collection}.id")
        if row_id in indexed:
            raise ValueError(f"duplicate ID in {collection}: {row_id}")
        indexed[row_id] = row
    return indexed


def load_graph(path: str | Path) -> Graph:
    """Read UTF-8 JSON. Raise ValueError for invalid graph data or OSError on I/O failure."""
    document = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(document, dict):
        raise ValueError("graph must be an object")
    version = document.get("schema_version")
    if type(version) is not int or version != 1:
        raise ValueError("schema_version must be the integer 1")

    stops = {key: _string(row.get("name"), "stop.name")
             for key, row in _records(document, "stops").items()}
    services = {key: _string(row.get("label"), "service.label")
                for key, row in _records(document, "services").items()}
    patterns = {}
    for key, row in _records(document, "patterns").items():
        service = _string(row.get("service_id"), "pattern.service_id")
        if service not in services:
            raise ValueError(f"unknown service in pattern {key}: {service}")
        stop_ids = row.get("stop_ids")
        if not isinstance(stop_ids, list) or len(stop_ids) < 2:
            raise ValueError(f"pattern {key} needs at least two stop occurrences")
        ordered = tuple(_string(stop, "pattern.stop_ids entry") for stop in stop_ids)
        if any(stop not in stops for stop in ordered):
            raise ValueError(f"unknown stop in pattern {key}")
        patterns[key] = service, ordered

    outgoing: dict[str, list[Edge]] = {stop: [] for stop in stops}
    seen_segments = set()
    for key, row in _records(document, "edges").items():
        pattern = _string(row.get("pattern_id"), "edge.pattern_id")
        if pattern not in patterns:
            raise ValueError(f"unknown pattern in edge {key}: {pattern}")
        _, ordered = patterns[pattern]
        index = row.get("from_index")
        if type(index) is not int or not 0 <= index < len(ordered) - 1:
            raise ValueError(f"invalid from_index in edge {key}")
        distance = row.get("distance_m")
        if type(distance) is not int or distance < 0:
            raise ValueError(f"distance_m in edge {key} must be a nonnegative integer")
        segment = pattern, index
        if segment in seen_segments:
            raise ValueError(f"duplicate segment for pattern {pattern} at {index}")
        seen_segments.add(segment)
        start, end = ordered[index:index + 2]
        outgoing[start].append(Edge(key, pattern, index, start, end, distance))

    expected_segments = sum(len(ordered) - 1 for _, ordered in patterns.values())
    if len(seen_segments) != expected_segments:
        raise ValueError("missing edge for one or more pattern segments")
    return Graph(stops, services, patterns,
                 {stop: tuple(edges) for stop, edges in outgoing.items()})
