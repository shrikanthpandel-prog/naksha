from . import Route, TraceSink
from .graph import Graph


def dijkstra(
    graph: Graph, origin: str, destination: str, *,
    trace: TraceSink | None = None,
) -> Route | None:
    """Return one route or None when the destination is unreachable."""
    raise NotImplementedError("dijkstra is pending")
