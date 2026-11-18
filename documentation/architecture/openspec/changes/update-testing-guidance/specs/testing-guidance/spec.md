## ADDED Requirements

### Requirement: Smallest sufficient test by default

Guides SHALL direct contributors to default to focused unit tests of observable behavior with explicit dependency injection, reserving integration and smoke tests for behavior unverifiable at a smaller scope. Integration and smoke tests SHALL name the contract, the material consequence of regression, and why a smaller test cannot verify it. Mocks SHALL NOT assert incidental call order or private implementation details.

#### Scenario: New integration test justifies its scope

- **WHEN** a contributor adds an integration or smoke test
- **THEN** the test names its contract, the material consequence of regression, and why a smaller test cannot verify the behavior

### Requirement: Wall time is never readiness evidence

Guides SHALL prohibit elapsed wall time as evidence of readiness, ordering, or non-occurrence. Tests SHALL use a handshake, barrier, or bounded poll of the actual condition; timeouts bound waits, not success. Deadline logic SHALL be tested with a controlled clock.

#### Scenario: Readiness waits on the condition, not the clock

- **WHEN** a test needs a service, process, or state to become ready
- **THEN** it synchronizes on the actual condition with a bounded wait instead of sleeping a fixed duration

### Requirement: Coverage as signal with affected-platform validation

Guides SHALL treat coverage as a signal, not a reason for elaborate fixtures or for excluding branches merely because they cannot be exercised locally. Numbering SHALL order numbered files economically in default serial discovery, cheapest and most fundamental first, but SHALL never establish dependencies between tests. This ordering is a convention, not a guarantee across explicit CLI file selection, collection plugins, or parallel execution. A green rerun SHALL NOT close an unexplained failure. Genuinely unsupported or explicitly out-of-scope platforms are exempt; supported-but-locally-untestable branches require an affected-platform validation route or a recorded blocker.

#### Scenario: Untestable-locally branch gets a validation route

- **WHEN** a branch covers a supported platform the author cannot test locally
- **THEN** the contribution records an affected-platform validation route or a blocker instead of claiming the branch exempt

### Requirement: DI-first with narrow seams and no test-only exports

Guides SHALL direct contributors to pass fakes or mocks through explicit interfaces rather than monkey-patching product internals, with narrow justified exceptions for standard-library and external boundaries. Public APIs SHALL NOT be widened and test-only exports SHALL NOT be added for coverage.

#### Scenario: Ambient dependency uses a narrow seam

- **WHEN** a test needs to control a clock, process driver, or other ambient dependency
- **THEN** it uses a narrow seam (e.g. controlled clock, fake child) while the public API stays unchanged
