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
