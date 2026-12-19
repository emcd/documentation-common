## Why

Fleet QA review found the testing guides both under-specify good test design (no smallest-test rule, no wall-time prohibition, no affected-platform route) and contradict themselves (numbering "enforces execution order" vs hierarchy-only language; absolute 100% coverage goal vs last-resort exclusions). Contributors copying the current examples can write mocks that silently verify nothing.

## What Changes

- `tests.md`: new smallest-test section (default to focused unit tests of observable behavior; explicit dependency injection with small fakes/contract-level mocks; integration and smoke tests only for behavior unverifiable at smaller scope; no mocks asserting incidental order or privates); integration/smoke tests must name the contract, the material consequence of regression, and why a smaller test cannot verify it; prohibit elapsed wall time as evidence of readiness, ordering, or non-occurrence (handshake, barrier, or bounded poll of the actual condition; timeouts bound waits, not success; controlled clocks for deadline logic).
- `tests.md` (expansion): causal readiness (observe complete publication, acknowledge critical-phase entry, positive controls for absence claims); one-deadline fail-fast reply handling; named resource ownership with bounded cleanup; immutable executable fixtures with private disposable copies for deliberate writer overlap; child-scoped environment and working directory; controlled one-factor diagnosis separating mechanism reproduction from historical attribution. Reviewer packet and flake-evidence recording stay in the agents-common review procedure, linked rather than duplicated.
- `tests-python.md`: reinforce existing DI-first guidance (explicit interfaces over monkey-patching; narrow justified exceptions for stdlib/external boundaries) with a link to the common rule; retarget the distribution lookup example to stdlib `importlib.metadata` (done in 1.0.9, referenced for completeness); replace the contradictory coverage/numbering language rather than appending alongside it.
- `practices-rust.md`: link the common rule and illustrate narrow seams for clocks, process drivers, and ambient dependencies; no widened public APIs or test-only exports for coverage.
- `practices.md`, `validation.md`: numbering orders numbered files economically in default serial discovery without creating dependencies between tests; coverage is a signal, not a reason for elaborate fixtures or exclusions of branches that cannot be exercised locally; use affected-platform validation with justified last-resort exclusions; a green rerun does not close an unexplained failure. Genuinely unsupported or explicitly out-of-scope platforms are exempt; supported-but-locally-untestable branches require a validation route or a recorded blocker.

## Capabilities

### New Capabilities

- `testing-guidance`: normative test-design rules for the common guides (smallest-test default, integration/smoke justification, wall-time prohibition, coverage-as-signal, affected-platform validation, numbering-orders-in-serial-discovery, green-rerun rule, DI-first with narrow seams and no test-only exports, causal readiness with positive controls, single-deadline fail-fast replies, resource ownership and bounded cleanup, immutable executable fixtures, child-scoped state, controlled-comparison diagnosis).

### Modified Capabilities

- None. Existing specs cover publishing and migration behavior, not guide content.

## Impact

- Affects `documentation/common/tests.md`, `tests-python.md`, `practices.md`, `practices-rust.md`, `validation.md` (prose guides only; no code, no site behavior, no URLs).
- Downstream: `agents-common` staged copies re-ingest the changed guides on their next re-stage (their normal manifest flow); no map changes needed (same files, no renames).
