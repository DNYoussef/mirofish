# ARCHIVED (KILL disposition)

Per the 2026-07-05 portfolio audit (SYNERGY-PLAN.md), mirofish is **KILL-listed**:
there is no configuration in which the shipped frontend works (the mandatory API-key
gate rejects all browser traffic, but the SPA sends no key) — a product with a
designed outage and zero users. Kept as reversible git history.

Security hardening applied before archival:
- The three raw simulation-directory resolvers (simulation_read_service,
  simulation_run_routes, simulation_runner) now route through
  `utils/paths.contained_join`, which rejects path-traversal (`../..`) instead of
  joining user input into the data root with a bare `os.path.join`.

Do not resume active development. This marker is reversible (`git rm ARCHIVED.md`).
