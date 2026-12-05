# Routing engine

Import `load_graph` from `routing_engine.graph`. The returned graph holds stop names, service labels, pattern metadata and outgoing edges indexed by stop ID. Treat the loaded graph as read-only during queries.

| Function | Objective |
| --- | --- |
| `dijkstra.dijkstra` | Minimum sum of metres |
| `bfs.bfs` | Minimum number of directed edges |
| `bfs.minimum_transfers` | Minimum number of transfers |
| `dfs.bounded_dfs` | Alternative routes without repeated physical stops, within search limits |

All functions accept stop IDs and an optional trace callback. Equal-cost single routes may return any optimum. Unknown stops raise ValueError. A known origin equal to its destination returns the zero-edge route, including as the sole DFS result. An unreachable single-route query returns None. DFS returns an empty routes tuple when it finds no route.

Transfer routing needs incoming segment state. Two paths reaching the same stop can have different costs for the next boarding. The route result retains edge IDs so the caller can reconstruct continuations and distinguish parallel edges.

DFS accepts nonnegative max_hops and positive max_paths and max_expansions. An expansion is processing one partial path. Mark limit_reached when result count reaches the cap or a hop or expansion budget prevents exploring an eligible branch. Validate inputs before search. All routing functions currently raise NotImplementedError.
