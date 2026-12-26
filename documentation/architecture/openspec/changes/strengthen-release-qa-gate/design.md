## Context

Fleet review (Agents Owner, operator-requested) verified the gap in tree: the strong only-after-QA-passes rule lives solely in the staged Python release guide; the generic guide has no CI gate; no Rust release guide exists; and the agents entrypoint routes agents to no release guide for any language. A prior Tier-1 review of the Python guide's own gate hardened run selection from time-based to exact branch/SHA/push-event identity with explicit completed/success verification and verified-SHA tagging. This change lifts that hardened rule into the language-neutral guide all overlays inherit, so the gate holds regardless of language or agent routing.

The related routing changes (agents entrypoint sentence and standards list) live with the Agents Owner and are not bundled here. The Rust-specific overlay is bundled in this change after the Rust Template Owner supplied its specifics, and the Python guide's Alpha Checkpoint is aligned in this change because the generic gate would otherwise contradict its linked Python procedure.

## Goals / Non-Goals

**Goals:**
- Codify the exact-commit QA gate once in `releases.md`, in tool-neutral language overlays can specialize.
- Keep every existing heading and anchor unchanged.

**Non-Goals:**
- No agents-template routing changes (Agents lane).
- No changes to Python RC/final/patch mechanics beyond single-ref
  push hygiene (`--no-follow-tags`, full tag refs).

## Decisions

- **Generalize the Tier-1-hardened Python pattern, not the original time-based wording:** positive selection by branch, head SHA, and push event; explicit completed/success conclusion; stop on missing, ambiguous, mismatched, or failed runs; tag the verified SHA and push only the intended tag ref. Alternative (copying the Python guide's time-based alpha selection) rejected: Tier-1 already found that shape accepts another branch's green run, so the Python Alpha Checkpoint is aligned to the same pattern in this change rather than left contradicting the generic gate.
- **Generic wording, overlay mechanics:** the common guide names the QA workflow and run identity abstractly; workflow names and CLI spellings stay in language overlays. Alternative (naming GitHub CLI flags in the common guide) rejected: Rust and Python overlays own their spellings.
- **Bundled Rust overlay after specifics supplied:** once the Rust Template Owner supplied the qa event-selection caveat, single-field cargo version sync, releaser dry-run semantics, manual alpha shape, and ARM macOS requirement, the overlay joined this change instead of a second cycle, so the generic guide references both overlays from first publication and agents staging can take both guides in one re-stage. Alternative (generic-only first) rejected after specifics arrived: no guessing risk remained.

## Risks / Trade-offs

- [Generic text too abstract to change agent behavior alone] → Mitigation: the Agents lane lands the universal entrypoint sentence and routing in parallel; overlays carry concrete run selection.
- [Downstream staged copies teach the old ungated flow until re-staged] → Agents re-ingest on their normal manifest flow after release; no map changes (same file, no renames).
