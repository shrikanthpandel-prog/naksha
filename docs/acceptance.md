# Acceptance cases

The current automated checks cover graph validation, the scaffold files and routing placeholders. The outcomes below are targets for future routing and integration work.

| Query or condition | Expected outcome on the sample graph |
| --- | --- |
| A to C by Dijkstra | l0 then c1, 250 metres and one transfer |
| A to C by BFS | x0, one hop |
| A to C by minimum transfers | Either x0 or c0 then c1, both zero transfers |
| A to A | A single stop and zero hops, metres and transfers |
| C to A or A to Z | Unreachable with no reversed or invented edges |
| A to unknown stop | Input error |
| DFS A to C with hop cap 1 and generous other caps | x0 is found and limit_reached is true because longer branches were pruned |
| DFS A to C with hop cap 4 and generous other caps | x0, l0/c1 and c0/c1, with no repeat visits to B inside one path |
| DFS A to C with path cap 1 | At most one result and limit_reached is true |
| Trace cap reached | Same route outcome and truncated trace |
| Invalid JSON, bad references or invalid weights | Clear rejection |
