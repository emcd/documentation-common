## Why

The Python release guide now gates every tag on a passing QA run for the exact commit being tagged, after Tier-1 hardening found time-based run selection could accept another branch's green run. The generic release guide every language relies on states no CI gate at all: its quality gate is local validation only, and its patch flow tags with no gate step. Agents in Rust projects receive no routed release guide at all, so nothing stops a tag pushed before CI is green, leaving a failed remote tag to delete and re-tag.

## What Changes

- `releases.md`: strengthen the Pre-Release Quality Gate with the universal exact-commit rule (push the branch first, positively select the QA workflow push run for that branch and head SHA, require completed success explicitly, stop on missing, ambiguous, mismatched, or nonzero results, and tag only the verified SHA); mirror tag-target verification in Branching and Tagging; insert the same gate between patch development and patch tagging.
- No new guide in this change. A Rust overlay (`releases-rust.md`) follows as a separate change co-designed with the Rust Template Owner once the generic gate lands; agents-template routing for the generic guide is the Agents lane's separate change.

## Capabilities

### New Capabilities

- `release-qa-gate`: universal rule that no release tag is created or pushed until the governing QA workflow has passed on the exact commit the tag will point at, with positive run identification and fail-closed stops.

### Modified Capabilities

- None. Existing specs cover publishing mechanics, not guide content.

## Impact

- Affects `documentation/common/releases.md` only (prose guide; no heading or anchor changes, no URLs).
- Downstream: `agents-common` staged copies re-ingest the strengthened guide on their next re-stage; agents-template routing lands on that lane separately.
