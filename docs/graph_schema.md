# Graph schema v1

UTF-8 JSON object with integer `schema_version` equal to 1 and these arrays. IDs are nonblank, case-sensitive strings and unique within their collection. Each field below is required. Readers may ignore extra fields.

| Array | Fields |
| --- | --- |
| `stops` | `id`, `name` (nonblank display string) |
| `services` | `id`, `label` (nonblank bus line label) |
| `patterns` | `id`, `service_id` referencing a service, `stop_ids` with at least two ordered stop references |
| `edges` | `id`, `pattern_id` referencing a pattern, integer `from_index`, nonnegative integer `distance_m` |

A service is a passenger-facing bus line. A pattern is one ordered variant of that line. A stop occurrence is identified by the pattern ID and its zero-based index. An edge at index i connects the stop at i to the stop at i+1 in that direction. Every consecutive pair of occurrences requires exactly one edge. Parallel connections use different pattern segments and edge IDs. Reverse travel requires its own directed segments. Isolated stops and zero-distance edges are valid.

The loader builds outgoing adjacency by physical stop. Staying aboard requires the same pattern and the immediately following segment index. Other connections at a shared stop require another boarding, even on the same line. Initial boarding counts as zero transfers. This models topology and distance. Timetables, walking links and real-time arrivals are outside v1.
