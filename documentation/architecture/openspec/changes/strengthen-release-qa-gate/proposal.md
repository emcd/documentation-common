## Why

The Python release guide now gates every tag on a passing QA run for the exact commit being tagged, after Tier-1 hardening found time-based run selection could accept another branch's green run. The generic release guide every language relies on states no CI gate at all: its quality gate is local validation only, and its patch flow tags with no gate step. Agents in Rust projects receive no routed release guide at all, so nothing stops a tag pushed before CI is green, leaving a failed remote tag to delete and re-tag.

## What Changes

- `releases.md`: strengthen the Pre-Release Quality Gate with the universal exact-commit rule (push the branch first, positively select the QA workflow push run for that branch and head SHA, require completed success explicitly, stop on missing, ambiguous, mismatched, or nonzero results, and tag only the verified SHA); mirror tag-target verification in Branching and Tagging; insert the same gate between patch development and patch tagging.
- `releases-rust.md` (new): Rust overlay mirroring the Python release structure with Rust specifics supplied by the Rust Template Owner (qa workflow run selection by branch event, single Cargo version field and tag sync, signed annotated tags, releaser tag/dry-run semantics, manual alpha checkpoints that really publish), wired through the site index, contribution overlay list, and the generic guide's overlay references.
- `releases-python.md`: align the Alpha Checkpoint with the same exact-commit gate (the generic guide would otherwise be contradicted by its linked Python procedure), separate the next-cycle development marker push from the branch push, and never bulk-push tags.
- Agents-template routing for the new guides is the Agents lane's separate change.

## Capabilities

### New Capabilities

- `release-qa-gate`: universal rule that no release tag is created or pushed until the governing QA workflow has passed on the exact commit the tag will point at, with positive run identification and fail-closed stops.

### Modified Capabilities

- None. Existing specs cover publishing mechanics, not guide content.

## Impact

- Affects `documentation/common/releases.md`, new `documentation/common/releases-rust.md`, `documentation/common/releases-python.md` (alpha checkpoint and tag pushes only), `documentation/index.md`, and `documentation/common/contribution.md` (prose guides; new Rust guide anchors only, no existing anchor changes, no existing URLs).
- Downstream: `agents-common` staged copies re-ingest the strengthened guide on their next re-stage; agents-template routing lands on that lane separately.
