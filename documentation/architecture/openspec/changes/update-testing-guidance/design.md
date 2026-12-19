## Context

Fleet QA lead (qa-czar, operator-commissioned) reviewed the common testing guides and found three gaps plus two internal contradictions, with placement and wording agreed in advance (including a generic supervisor-style example replacing the Cistella-specific one, and a platform-scope distinction: genuinely unsupported or explicitly out-of-scope platforms are exempt; supported-but-locally-untestable branches require a validation route or a recorded blocker). The related reviewer/flake-ownership guidance lives with Agents Owner, not here; the canonical test-design rules belong in Documentation Common. Current state verified against the tree: the Rust guide already states external unit tests are still unit tests (`practices-rust.md`); `tests-python.md` says numbering enforces execution order (contradicts its own hierarchy language); coverage is stated as an absolute 100% goal. A later expansion, agreed with the QA lead from the same evidence catalog, added causal readiness and positive controls, single-deadline fail-fast replies, resource ownership and bounded cleanup, immutable executable fixtures, child-scoped state, and controlled-comparison diagnosis to this same change rather than a second testing-guidance change, keeping one normative contract.

## Goals / Non-Goals

**Goals:**
- Codify smallest-test-default, integration/smoke justification, and wall-time prohibition in `tests.md`.
- Reconcile coverage and numbering language in place (replace, not append): coverage as signal, numbering as organization.
- DI-first wording with narrow seams in `tests-python.md` / `practices-rust.md`, linked to the common rule, with no test-only exports.

**Non-Goals:**
- No reviewer-workflow or flake-ownership guidance (Agents Owner's track).
- No changes to coverage tooling, CI gates, or site behavior.
- No example that names a specific fleet service as the only illustration.

## Decisions

- **One tests-focused proposal, not three small edits:** the coverage/numbering items edit existing normative text, which needs explicit reconcile-not-append treatment; bundling keeps the review coherent. Alternative (three separate commits) rejected: the contradictions span guides and must land consistently.
- **Replace, don't append, contradictory language:** adding the new rules alongside "enforces execution order" and "always aim for 100%" would leave the guides self-contradictory. Alternative (append-only) rejected by Tier-1 precedent on this exact point.
- **Generic examples with one fleet illustration at most:** the supervisor-reports-active vs service-accepts-operation shape, not Cistella-specific narrative. Alternative (concrete fleet war story) rejected: examples must stay portable across consumers.
- **Expand the still-open testing-guidance change instead of a second change:** the new rules extend the same normative `tests.md` contract and share its release. Alternative (narrow follow-up change) rejected to avoid two overlapping delta specs for one capability; reviewer packet and flake-recording policy remain the Agents lane.

## Risks / Trade-offs

- [Existing downstream copies teach the old rules until re-staged] → Agents re-ingest on their normal manifest flow after release; no map changes (same files, no renames).
- [100% coverage reframing reads as lowering the bar] → Mitigation: keep the systematic-coverage discipline section; the change is about *why* exclusions happen (affected-platform validation, justified last resort), not about testing less.
- [DI wording duplicates across guides] → Common rule lives once in `tests.md`; overlays link to it rather than restating.
