from . import Route, TraceSink
from .graph import Graph


def bfs(
    graph: Graph, origin: str, destination: str, *,
    trace: TraceSink | None = None,
) -> Route | None:
    """Return one route or None when the destination is unreachable."""
    raise NotImplementedError("bfs is pending")


def minimum_transfers(
    graph: Graph, origin: str, destination: str, *,
    trace: TraceSink | None = None,
) -> Route | None:
    """Return one route or None when the destination is unreachable."""
    raise NotImplementedError("minimum_transfers is pending")
