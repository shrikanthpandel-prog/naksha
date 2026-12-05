"""Shared types exchanged by routing algorithms and backend integration."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal, TypedDict


@dataclass(frozen=True, slots=True)
class Route:
    stop_ids: tuple[str, ...]
    edge_ids: tuple[str, ...]
    distance_m: int
    transfers: int


@dataclass(frozen=True, slots=True)
class DfsResult:
    routes: tuple[Route, ...]
    limit_reached: bool


class TraceEvent(TypedDict):
    event: Literal["expand", "consider_edge", "finish"]
    stop_id: str | None
    edge_id: str | None


TraceSink = Callable[[TraceEvent], None]
