# Draft route API v1

Integration target is `POST /v1/routes` with JSON. Example request

```json
{"origin":"A","destination":"C","algorithm":"bfs","include_trace":false}
```

Required nonblank stop IDs are `origin` and `destination`. Algorithm is one of `dijkstra`, `bfs`, `minimum_transfers` or `bounded_dfs`. `include_trace` is optional and defaults to false. DFS additionally requires integer `max_hops`, `max_paths` and `max_expansions` within the server's configured limits. Those fields apply only to DFS. Reject unknown request fields.

Every response has `status`, `routes`, `limit_reached`, `trace` and `error`. Example HTTP 200

```json
{"status":"ok","routes":[{"stop_ids":["A","C"],"edge_ids":["x0"],"distance_m":800,"transfers":0}],"limit_reached":false,"trace":null,"error":null}
```

| HTTP | Status | Meaning |
| --- | --- | --- |
| 200 | `ok` | At least one route found |
| 200 | `unreachable` | Search completed within limits with no route |
| 200 | `no_result_within_limits` | DFS reached a limit with no route |
| 400 | `invalid_request` | Malformed JSON, invalid fields or unknown stops |
| 500 | `internal_error` | Unexpected server failure |

For errors use empty routes, false limit_reached, null trace and an error object with string `code` (the status value) and `message`. Avoid leaking internal errors. For all other responses error is null. Only DFS can set limit_reached. Use [trace format](trace_format.md) when trace is requested. The backend must enforce finite DFS and trace caps before exposing the API.
