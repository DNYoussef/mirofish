# ARCHIVED (KILL disposition)

Per the 2026-07-05 portfolio audit, MiroFish is archived: there is no
configuration in which the shipped frontend works because the mandatory API-key
gate rejects browser traffic while the SPA sends no key. The repository remains
available as reversible history, not as an active product.

Security hardening applied before archival:

- All five previously raw request-derived simulation-directory resolvers use
  `utils.paths.contained_join`, which rejects path traversal instead of joining
  request input directly into the data root.

Do not resume active development without a new owner and production plan.
