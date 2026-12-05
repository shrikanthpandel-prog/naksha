from . import DfsResult, TraceSink
from .graph import Graph


def bounded_dfs(
    graph: Graph, origin: str, destination: str, *,
    max_hops: int, max_paths: int, max_expansions: int,
    trace: TraceSink | None = None,
) -> DfsResult:
    """Enumerate bounded alternatives and report when a search limit is reached."""
    raise NotImplementedError("bounded DFS is pending")
