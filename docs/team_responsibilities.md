# Module ownership

| Owner | Modules | Handoff |
| --- | --- | --- |
| You | `frontend/`, `backend/`, API and trace integration, future Cloudflare Workers deployment | Convert Python results into the shared response and trace envelopes |
| Teammate 1 | `preprocessing/`, raw and processed data, graph schema and construction with `routing_engine/graph.py` | Export versioned JSON that the loader accepts and document provenance and distance method |
| Teammate 2 | `routing_engine/dijkstra.py`, `bfs.py`, `dfs.py` and future algorithm tests | Return shared result types and emit documented traces |

All three review changes to the schema, shared routing types, fixture and acceptance cases. Each owner supplies tests for changes to their module. Keep the sample synthetic and small.
