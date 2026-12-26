## Context

`agents-common` ships the `emcd-agents` package (plus an agentsmgr distribution built from it); `python-project-common` ships the `emcd-projects` package. Both repositories are otherwise Copier templates plus shared infrastructure (agents-common: template, distribution, copier/answers, data files, runbooks; python-project-common: template, reusable GHA workflows, answers; rust-project-common, already package-free: template, render validation, guides, CI, plus cross-repo workflows as referenced infrastructure). The operator direction is to extract both packages into explicit software homes, leaving four repositories with no developed or distributed software — each still hosting its own structured documentation pointing at the common site. No package-free project template exists; `documentation-common` itself (Sphinx scaffold, docs-only Hatch develop env, reusable-workflow publishing, no package build) is the proven prototype. Stakeholders: Agents Owner, Python Template Owner, Rust Template Owner, Advisor (consulted), operator (final signoff; repository homes and accountable owners decided outside this proposal). Operator pre-review: operator convened the five-party convergence and directed this draft; each per-move cutover remains an explicit operator approval. Tier-1 review requested; Tier-2 follows for trust-surface items.

## Goals / Non-Goals

**Goals:**
- One neutral package-free Copier template owned by `documentation-common`, with variants via answers files only.
- A single default docs toolchain, chosen by comparing lock/CI/local behavior — not a permanent Hatch-vs-uv matrix.
- Both packages extracted with interfaces preserved (or breaks recorded) and registry identities gated; repository homes and owners decided outside this proposal.
- Populated output paths byte-identical; canonical common-docs URLs stable through extraction.

**Non-Goals:**
- No self-migration of `documentation-common` onto the new template (deliberate later step, explicitly out).
- No registry-side moves, tag pushes, or history rewrites in this proposal (gated follow-ups with their own approvals).
- No per-consumer template forks; no new runtime package or framework in any root.
- No Copier template in the extracted software homes beyond what their own distribution needs.

## Decisions

- **Sphinx as generator over Nikola/static alternatives:** Intersphinx (real `objects.inv`) is decisive for cross-linking project docs with common docs; Rustdoc has no equivalent. Alternative (Nikola) rejected: weaker fit for API-free standards docs plus versioned URL contract.
- **Docs-only Hatch develop env acceptable as steady state; single default decided by comparison (UV, 2026-12-22):** the fleet already runs docs builds through Hatch develop envs and per-project pins (Agents Owner, Python Template Owner); a UV-managed locked docs env is Advisor's default preference. Decide by building both against the same fixture (lockfile behavior, CI green, local entrypoint parity) rather than by toolchain loyalty. Decided: UV wins on locked deps (committed `uv.lock`; `--locked` refuses stale locks), CI reproducibility, and package-free cleanliness (`package=false` by construction versus Hatch `skip-install` opt-in); Hatch retains nicer named-script ergonomics; output HTML was identical. Docs-only entrypoints need no command macros — the locked `uv run` docs commands are documented directly. Any future Python-template Hatch replacement would need a separately evaluated macro layer for bundled commands such as `linters`/`testers`; that question is not assumed here. Either outcome satisfies "package-free" defined as no installable application/library payload — Sphinx conf, Copier assets, workflow YAML, and narrow validation scripts remain reviewed code, never a data-only exemption.
- **Extracted packages go to new repos with continuity preserved:** repository homes and owner assignment are decided outside this proposal; recorded here only as context, the decision it presupposes. What this proposal constrains is interface continuity — distribution names, template workflow inputs, and generate/consume contracts are preserved across the move, with breaks explicitly recorded. Alternative homes or owners are neither selected nor rejected here.
- **Boundaries by path/ownership, not file extension:** template/Copier/answers/validation-fixtures/workflows stay; package sources, changelogs, publish jobs/credentials, executable builders move. Intentionally emitted template sources are not root-owned developed software. CI boundary guards (fail on Python sources outside template/ and script dirs) prevent re-accumulation.
- **One neutral template with a small contract:** per-consumer distribution/template/workflow logic stays consumer-owned via narrow extension points; named render fixtures may represent consumer classes without becoming variants. Alternative (per-consumer forks or per-repo if/else switchboard) rejected: forks recreate the drift just eliminated.

## Risks / Trade-offs

- [Toolchain comparison deadlocks on preference] → Scorecard fixed in tasks (lockfile, CI green, local entrypoint parity, no-duplication); operator picks on evidence.
- [Silent interface break on move (imports, pins, trusted publishers)] → Extraction inventory plus interface-preservation receipts before any registry-side move; intentional breaks recorded explicitly.
- [Template drift back into forks] → Answers-level variance only, enforced by the base contract plus render-fixture review.
- [Docs-only label used to dodge review of executable config] → Advisor constraint carried: Sphinx conf, Copier/Jinja, workflow YAML, validation scripts are reviewed code.

## Migration Plan

Gate policy (enforced at each step; gates live here, not as task checkboxes — reporting CI evidence grants no push or dispatch permission):

- Proposal approval authorizes comparison builds and read-only inventories only. No template authoring, no extraction work, no moves.
- Homes and owners are recorded by operator decision outside this proposal and are a prerequisite for migration planning and any move — but read-only inventory does not wait on them.
- Template authoring requires the reviewed ownership/extension contract plus the chosen toolchain default.
- Cutover requires staged proof (fresh render, update fixtures, pre-cutover interface evidence, rollback plan with retained good sources and artifacts, coordinated old/new publishing authorization) plus Tier-1 and Tier-2 review plus operator approval per move.

Steps:
1. Toolchain comparison build-off (task group 1); record the single default.
2. Read-only extraction inventories (task group 2); operator records homes/owners in parallel or after (task group 3).
3. Ownership/extension contract published and reviewed; template authoring with render and update fixtures (task group 4). Boundary-guard allowlists MUST admit reviewed Sphinx conf.py and render/validation fixtures outside template/script dirs.
4. Staged review (Tier-1, then Tier-2 for trust-surface items); operator approval per move; execute with per-move stop/rollback criteria (task group 5).
5. Rollback: each move is independently revertible to retained good sources and artifacts with coordinated old/new publishing authorization; git refs and pins are reversible, registry history is not — registry moves require pre-authorized acceptance of that asymmetry, and secret values are never recorded. Template adoption is opt-in per consumer.

## Open Questions

- Exact new repository names (decided outside this proposal, not tracked here).
- Dated docs sunset for old origins (separate decision, unchanged by this proposal).

## Ownership and extension contract (task 4.1)

Draft amended after cross-owner review 2026-12-25 (lane reviews received from Agents, Python, Rust, and Git Hooks Owners and folded in) and operator correction the same day reframing it as an alternative base template. Publication follows Tier-1 re-review and operator approval; this contract authorizes no template authoring by itself beyond the gated tasks it records.

### Scope

The package-free Copier template, owned by `documentation-common`,
renders docs-only project shape for repositories that host structured
Sphinx documentation and develop or distribute no software:

- template/infrastructure roots after extraction (`python-project-common`,
  `agents-common`, `rust-project-common`, and later this repository);
- standalone documentation-only projects generated fresh.

It is an **alternative base template, not a complement or overlay**:
a project selects it *instead of* the Python or Rust base template
when the project is not tied to either language and develops no
software. It never layers into a product template's rendered output,
and no downstream product consumer receives both templates. The only
coexisting template is the secondary agents-common overlay, applied
on top of whichever base template was selected. Confirmed by all
template owners 2026-12-25. Template/infrastructure roots follow the
same substitution rule: a root switches its base template only once
extraction retirement of the product-shaped pyproject and docs
scaffold is done or lands in the same reviewed change, so at any
moment exactly one base template writes `pyproject.toml`,
`documentation/conf.py`, and the pre-commit configuration. For Rust
roots that retirement is
`enable_documentation=false`, which stops the product template
rendering its starter docs tree and docs jobs; after the switch this
template is sole writer of that retired scaffold surface. Dual-base
co-residence is not a supported mode.

This repository remains not a Copier consumer of its own template, and
self-migration stays a later, separately decided step.

### Principles

- One neutral template; variants ride answers files only, never forks.
- Alternative to the language base templates, never a complement or
  overlay layered onto them; only the secondary agents template
  coexists with the selected base.
- No reciprocal dependency on `python-project-common` reusable
  workflows. Publication, if ever needed, is owned here (see the
  deferred publication surface below).
- Populated output paths stay byte-identical across extraction moves.
- Canonical common guides are linked (floating `v1`), never copied
  into consumers; the shared-docs URL contract is verified against
  the real legacy-link inventory before any consumer cutover.
- Sphinx is the generator; Intersphinx (`objects.inv`) is decisive.
- Docs toolchain, decided 2026-12-22: UV-managed locked docs env
  (`[dependency-groups]` plus `[tool.uv] package=false`), committed
  `uv.lock`, entrypoints are direct `uv run --locked --group docs`
  commands documented in the rendered maintenance guide. No command
  macros; docs-only needs none.

### Homes and owners recorded (group 3, operator-confirmed 2026-12-25)

- `emcd-agents` is produced by `python-agentsmgr` (Agents Owner lane).
  The duplicate `sources/agentsmgr` copy in `agents-common` retires in
  group 5, not by this template.
- `emcdproj.website` functionality is owned by `doxite` (Doxite
  Owner); templates have cut over or are cutting over to it. The
  remaining `emcdproj` core is website-serving scaffolding only and
  retires with the package at dissolution.
- `git-hooks-common` is owned by Git Hooks Owner; releases are exact
  immutable tags (`v1.0.0` current), consumers pin by exact `rev`.

Extraction inventories and receipts (tasks 2.1–2.4) are recorded in
the `documentation-common` notebook artifacts, including trusted
publishing identities (environment names only, never secret values).

### Owned file set (rendered and updated by this template)

| Path | Notes |
| --- | --- |
| `pyproject.toml` | Docs-only UV shape: project metadata, `docs` dependency group, `package = false`. Rendered only when this template is the selected base. |
| `uv.lock` | Generated lock, committed; `--locked` builds only. |
| `documentation/conf.py` | Static version (no package import), MyST plus heading anchors, per this repo's deliberate divergences. |
| `documentation/index.md` | Toctree including the consumer's own guides; common guides linked remotely, not vendored. |
| `documentation/_static/` | Theme overrides only if the scaffold needs them. |
| `.auxiliary/configuration/copier-answers.yaml` | The sole base answers file (see below). |
| `.auxiliary/configuration/pre-commit.yaml` | Fleet-path shared hooks wiring (installed with `pre-commit install -c`), including the fixup guard consumed from `emcd/git-hooks-common` at an exact immutable `rev`. No root-level `.pre-commit-config.yaml` in any consumer class. |
| `documentation/maintenance.md` | Rendered maintainer notes: layout, build commands, workflow gates, sync checklist. |

### Deferred publication surface

The initial template renders no documenter caller and publishes no
website. Publisher configuration is deferred with it: the template
renders neither `.auxiliary/configuration/doxite/general.toml` nor
`.auxiliary/configuration/website.toml`, because a generated canonical
config would shadow an adopting root's retained legacy config (the
publisher prefers valid canonical configuration and warns on the
ignored legacy file rather than failing). Instances ship no packages or API documentation, so they
have none of the GitHub Pages publishing need that Python and Rust
product instances have. This template deliberately does not depend
on the `python-project-common` reusable documenter workflow: that
would create a reciprocal dependency between the two template
projects. If a publishing need is demonstrated later, this repository
will own a reusable `.github/workflows/xrepo--documenter.yaml`
workflow for all instances to call, plus rendered caller stubs in
instances; that addition is a separate change with its own review.
Until then, adopting this template in a root with an existing
published docs site is gated on that root not needing publication, or
on the owned reusable existing. This repository's own site continues
on its current caller independently; self-migration remains later.

### Merged file sets (template contributes, consumer content preserved)

| Path | Rule |
| --- | --- |
| `.gitignore`, `.auxiliary/.gitignore` | Template lines unioned with consumer lines; scratch entries `/scribbles/` and `/temporary/` under `.auxiliary/` always present (task-template `todos/2`). Conflicts surface; never silently dropped. |
| `README.md` | Seeded for fresh projects via `_skip_if_exists`; existing root READMEs are consumer-owned prose (template/infrastructure roots keep theirs, including product catalog and badge blocks) and are preserved untouched on update, so the scaffold never creates recurring three-way conflict surface. |
| `CHANGELOG.md` | Fresh projects get the Keep-a-Changelog skeleton; existing consumer changelogs are preserved untouched. |
| `LICENSE.txt`, `.editorconfig`, `.gitattributes` | Fresh projects get the fleet seeds via `_skip_if_exists`; existing consumer versions are preserved untouched on copy and update, so an existing license (and its copyright holder) and consumer editor/filter settings survive adoption coherently. Keeping the seeded LFS filters in `.gitattributes` requires Git LFS installed (`git lfs install`); absent a deliberate decision to keep them, a fresh root may remove the lines. First-copy adoption into an existing root retains the consumer versions by this same skip. |
| `.gitignore`, `.auxiliary/.gitignore` (first copy) | A first copy over an existing tree overwrites both ignore files with the template lines (copy semantics, no merge); the migration procedure therefore requires deliberate union against the checkpoint: every consumer ignore line is reviewed and retained alongside the template lines, with `/scribbles/` and `/temporary/` always present. Updates three-way merge thereafter. |

### Preserved file sets (never rendered or updated by this template)

- Product template assets: `template/**`, `copier.yaml` of the Python,
  Rust, and agents templates, and their own answers files.
- Package sources until group 5 retirements: `sources/**` in
  `agents-common` and `python-project-common`; `distribution/**` in
  `agents-common`.
- Agent configuration owned by the agents-common populate:
  `.auxiliary/agents/**`, coder settings, skills, and the `openspec`
  symlink. This template never renders agent files.
- Consumer documentation content: `documentation/common/**` (canonical
  guides live remotely), `documentation/architecture/**` (consumer
  specs and designs), and any consumer-authored guides.
- Consumer workflows (all of them while publication is deferred), and
  consumer scripts under `.auxiliary/scripts/`.
- Publisher configuration at either established path,
  `.auxiliary/configuration/website.toml` and
  `.auxiliary/configuration/doxite/general.toml`. Both are
  consumer-owned while publication is deferred; existing roots keep
  whichever they already have, untouched.

### Answer-file provenance

- There is exactly one base answers file per root:
  `.auxiliary/configuration/copier-answers.yaml`, unsuffixed. It
  belongs to whichever base template generated the root — Python,
  Rust, or package-free — and its recorded `_src_path` names that
  template. A root never carries two base answers files, and a base
  answers file is never suffixed by template name. The only suffixed
  answers file is the secondary overlay's:
  `.auxiliary/configuration/copier-answers--agents.yaml`.
- Package-free questions stay minimal: project name, documentation
  major line, site URL/title where not derivable from the repository.
  For a fresh root those identities live in its base answers file.
  When a template/infrastructure root switches base templates after
  extraction, recorded identity values migrate into the same base
  answers file and its `_src_path` changes to the new template; the
  runbook names that migration explicitly. The base answers file is
  authoritative for base questions; if the agents answers mirror an
  identity value differently, that divergence is a conflict to
  surface, never a silent pick.
- Update order in any root is: update the selected base template by
  its runbook. Run `agentsmgr populate` only when the agents-common
  template was also synced or first applied in the same session
  (initial adoption counts); a package-free update on its own never
  triggers populate. There is no second base template to order
  against. Conflicts surface (task 4.3 fixtures prove local-only,
  upstream-only, and conflicting edits).

### Workflow and agents-file ownership

- No documenter caller is rendered initially (see the deferred
  publication surface). A package-free root acquires no tester or
  releaser workflows, because no product template is selected for it;
  its validation surface is the locked docs build plus the shared
  pre-commit hooks. Template repositories keep their reusable
  workflows as template-source infrastructure, independent of which
  base template dogfoods the root itself.
- Agent entrypoints, skills, coder configuration, discovery
  symlinks, the managed `.git/info/exclude` block, and the `openspec`
  symlink stay owned by agents-common populate (`agentsmgr populate`),
  per the established clone-setup procedure. The package-free template
  adds no files under `.auxiliary/agents/` and never renders or
  deletes anything under `.auxiliary/agents/` or
  `.auxiliary/configuration/coders/`. Its scaffold leaves
  `documentation/architecture/openspec/` present via a placeholder
  file (for example `.gitkeep`, since git and Copier do not carry
  empty directories) so populate's `openspec` symlink target is
  valid on first populate; the fixture asserts the symlink target
  after populate.

### Shared hooks

- The fixup guard is consumed directly from `emcd/git-hooks-common`
  at an exact immutable `rev` tag (current `v1.0.0`; never abbreviated,
  never floating), wired in the rendered pre-commit configuration.
  This supersedes the earlier two-part vendored pin (operator decision
  2026-12-28): no checker bytes are vendored into consumers.
- Rev bumps arrive only through template syncs; consumers never track
  a floating ref. The migration-only installer is not part of any
  template pin. Hook changes reach consumers only through template
  syncs (Git Hooks Owner remit).
- Base substitution includes hook wiring: after a root switches base
  templates, the product template is no longer selected, so it no
  longer renders or updates `.auxiliary/configuration/pre-commit.yaml`.
  This template then is sole writer of the hooks wiring and of hook
  pin bumps.

### Verification fixtures (task 4.3–4.6, planned)

Named render fixtures per consumer class: template/infrastructure
root, standalone docs-only project, and fresh-render-with-agents
populate. The fresh-render-with-agents fixture must prove: the
scaffold leaves `documentation/architecture/openspec/` present so
populate's symlink target is valid; populate after package-free
render materializes agents files without package-free deletions; and
no package-free update renders or deletes agent or coder config.
Update fixtures cover local-only edits (preserved), upstream-only
template changes (applied), and conflicting edits (surfaced, no
silent loss). Fresh renders must build docs with no
project package installed or imported, with no publish surface at
all, no generated publisher configuration at either established
config path, and shared-docs URL compliance is checked against the
real inventory (`objects.inv` resolution, canonical floating-major
links, no copied standards). Task 4.4 verification for the initial template
is the locked build of a fresh render; if the deferred publication
surface is later added, its own change gates integrated hosted
generate completion at that time.

### Open questions for reviewers

Resolved 2026-12-25 by the owning lanes, as corrected and confirmed
by operator feedback 2026-12-25/26: alternative-base scope (selected
in place of the language base templates, never a complement or
overlay), README exclusion for roots, tester wiring staying
product-owned (Rust), sole unsuffixed base answers file with populate
coexistence conditions for the secondary agents overlay (Agents),
checker consumption by exact remote rev (operator decision
2026-12-28), and no reciprocal dependency
on the Python lane reusable publisher workflow (publication deferred;
an owned reusable may be added later if a publishing need appears).

Remaining:

1. All owners: re-review this amended draft. Agents Owner and Python
   Template Owner each offered re-review of the amended text.
