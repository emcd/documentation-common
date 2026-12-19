## 1. Core rules in tests.md

- [x] 1.1 Add smallest-test section (focused unit tests default, explicit DI with small fakes/contract-level mocks, integration/smoke only for unverifiable-at-smaller-scope behavior)
- [x] 1.2 Add integration/smoke justification rule (contract, material consequence, why smaller cannot verify) with generic supervisor example
- [x] 1.3 Add wall-time prohibition (handshake/barrier/bounded poll, timeouts bound waits, controlled clocks for deadline logic)

## 2. Reconciliation of existing normative text (replace, not append)

- [x] 2.1 Reframe 100% coverage goal as coverage-as-signal with affected-platform validation and justified last-resort exclusions, keeping systematic-coverage discipline
- [x] 2.2 Rewrite numbering guidance so numbering orders numbered files economically in default serial discovery (cheaper, more fundamental tests first) without creating dependencies between tests, resolving the internal contradiction with the hierarchy language
- [x] 2.3 Add green-rerun rule to validation.md (a green rerun does not close an unexplained failure)

## 3. Overlay linkage (no duplication of the common rule)

- [x] 3.1 Reinforce DI-first wording in tests-python.md with link to the common rule; keep narrow stdlib/external-boundary exceptions
- [x] 3.2 Add narrow-seams illustration plus no-test-only-exports rule to practices-rust.md, linked to the common rule

## 4. Verification

- [x] 4.1 Sphinx build with zero warnings and anchor-ID check on all touched guides

## 5. Causal readiness, ownership, fixtures, and diagnosis (expansion)

- [x] 5.1 Extend readiness guidance with causal publication observation, critical-phase acknowledgement, and positive controls for absence claims
- [x] 5.2 Bound reply exchanges by one deadline with fail-fast handling of unexpected replies and preserved failures
- [x] 5.3 Add resource ownership and bounded cleanup guidance, retaining exactly one rendered ID for the new heading
- [x] 5.4 Require immutable executable fixtures, private disposable copies for deliberate writer overlap, and child-scoped environment and working directory
- [x] 5.5 Add controlled-comparison diagnosis steps separating mechanism reproduction from historical attribution
