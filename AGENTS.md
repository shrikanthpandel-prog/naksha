# NAKSHA engineering workflow

- Inspect the files and Git status where available. Preserve existing work.
- Explain changes, affected components and trade-offs before implementing substantial features. Include a small stack-learning exercise and checkpoint before unfamiliar work.
- Review shared contract changes with the team before implementation. Follow module ownership in docs/team_responsibilities.md.
- Keep work Python-first and CPU-friendly. Use synthetic test data and keep dependencies minimal.
- Run `python3 -m unittest discover -s tests -v` and report actual results and limitations.
- Keep secrets and generated datasets out of source control. Obtain approval before deployments, external changes, spending or destructive operations.
- Keep routing implementations with their assigned owner. Offer graduated hints when teammates are practising DSA.
