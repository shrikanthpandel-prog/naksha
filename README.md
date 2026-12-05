# NAKSHA

A Bengaluru public transport route planner for a three-person college DSA assessment. The starter milestone is to load a synthetic graph and agree on the interfaces that connect preprocessing, routing and frontend integration.

## Run the checks

Use Python 3.12 or newer from this directory. The scaffold runs directly from source with zero third-party dependencies.

```sh
python3 --version
python3 -m unittest discover -s tests -v
```

## Team contracts

- [Graph schema](docs/graph_schema.md)
- [API contract](docs/api_contract.md)
- [Trace format](docs/trace_format.md)
- [Acceptance cases](docs/acceptance.md)
- [Team responsibilities](docs/team_responsibilities.md)

## Stack and learning checklist

- **Python and unittest** handle graph loading and local verification. Run the checks, then change a copy of the fixture to give an edge a negative distance. Explain the resulting validation error.
- **JSON and adjacency lists** give preprocessing and routing a shared interchange format. Find the two directed connections from A to B, then identify which edge follows each occurrence of B on the loop.
- **HTML and HTTP/JSON** will connect the frontend to the backend. Read the request and response examples and explain how an unreachable route differs from an invalid request.
- **Cloudflare Workers** is the intended deployment platform for a later milestone. Review the Python integration approach with the team before choosing a runtime or adding infrastructure.

Checkpoint for feature work: each teammate can trace A to C using edge IDs and explain how a route or an error would reach the frontend.
