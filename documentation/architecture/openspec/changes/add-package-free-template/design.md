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
