## Why

`emcd-agents` (in `agents-common`) and `emcd-projects` (in `python-project-common`) are developed, versioned, and distributed software living inside repositories whose primary job is project templating and shared infrastructure. That coupling forces every template consumer to carry package release tracks, and every package release to carry template concerns. Extracting both packages into explicit software homes leaves four template/infrastructure repositories with no developed or distributed software — but those repositories still need to host their own structured documentation, which requires a package-free project shape that does not exist yet.

## What Changes

- Add a neutral, package-free Copier template owned by `documentation-common` as an alternative base template (selected in place of the Python or Rust base, never layered onto them) for projects with structured Sphinx documentation and no developed or distributed software. Sphinx is the generator (Intersphinx support decisive); variants ride answers files, not forks.
- Default docs toolchain chosen by comparison (UV-managed locked docs env, decided 2026-12-22; detached Hatch develop env was the compared alternative); the decision is data-driven, not a permanent Hatch-vs-uv matrix.
- Extract `emcd-agents` and `emcd-projects` into explicit software homes with package code, tests, build/release metadata, and runtime assets together, preserving package-maintainer responsibility by default. Repository homes and accountable owners are decided outside this proposal; extraction is a prerequisite for `python-project-common` and `agents-common` becoming consumers of the template, and this proposal defines the contract that extraction must satisfy (inventory, interface preservation, registry gating).
- Specify stay-behind boundaries by path and ownership per repository (template/assets/validation stay; package sources, changelogs, publish jobs/credentials, executable builders move). Guardrails prevent re-accumulation (CI boundary checks; anything shipping to PyPI or building an executable lives in a package repo).
- Keep all populated output paths byte-identical through the move; preserve PyPI distribution names, template workflow inputs, agentsmgr generate/consume contracts, and the shared-docs URL contract (floating `v1`, anchor stability).

## Capabilities

### New Capabilities

- `package-free-template`: neutral Copier template shape, consumer contract (owned/merged/preserved files), single default docs toolchain, Sphinx site with Intersphinx on real objects, template validation, and shared-docs URL compliance.
- `software-home-extraction`: extraction inventory (commands, modules, resources, workflows, pins, links, trusted-publisher identities), interface preservation or recorded breaks, and registry-side registration for publishing identity changes. Repository homes and owner assignments are decided outside this proposal.

### Modified Capabilities

- None. Existing specs (`publication-tracks`, `publisher-robustness`, `docs-url-migration`, `agents-source-switch`) are referenced, not changed.

## Impact

- Affects `documentation-common` (new template assets, new specs), `agents-common` and `python-project-common` (package extraction, boundary guards), downstream template consumers (no output-path changes expected), PyPI registries (publishing identity moves need registry-side gates), and the `documentation-common` GitHub Pages site (no URL changes; canonical versioned URLs stable through extraction).
