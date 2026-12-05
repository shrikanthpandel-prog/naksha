# Execution trace v1

Algorithms emit events to an optional callback. When disabled there is no trace payload. The API adapter wraps captured events as follows.

```json
{"schema_version":1,"events":[{"event":"consider_edge","stop_id":"A","edge_id":"x0"}],"truncated":false}
```

Events appear in callback order and always contain `event`, `stop_id` and `edge_id`. Use stop and edge IDs from the graph.

| Event | stop_id | edge_id |
| --- | --- | --- |
| `expand` | Stop being expanded | null |
| `consider_edge` | Edge source | Candidate edge ID |
| `finish` | null | null |

Emit finish once on normal completion, including an unreachable result. The adapter retains the first N events up to a server cap, marks `truncated` if it drops events, and leaves routing results unaffected. A truncated trace may omit finish. Repeated stop IDs can occur during exploration.
