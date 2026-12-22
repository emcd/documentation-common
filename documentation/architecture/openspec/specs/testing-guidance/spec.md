# testing-guidance Specification

## Purpose
Normative test-design rules for the common guides: smallest sufficient tests, readiness without wall time, coverage as signal, DI-first seams, causal readiness with single-deadline replies, resource ownership, immutable fixtures, and controlled diagnosis (synced from `update-testing-guidance`).

## Requirements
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

### Requirement: Causal readiness, single-deadline replies, and positive controls

Guides SHALL require tests to observe the actual transition that makes the next step safe, such as complete publication rather than file creation or a momentarily clean snapshot. When overlap matters, tests SHALL acknowledge entry into the critical phase before releasing another actor. Absence claims SHALL establish the observation boundary and show the observer can detect the event, with a known event as a positive control for detection where applicable. Operations spanning replies SHALL be bounded by one deadline that unrelated messages do not renew; tests SHALL fail immediately on an unexpected matching reply or nontransient error, retry only a named transient condition, and preserve the underlying failure with sanitized context on exhaustion.

#### Scenario: Absence claim backed by a positive control

- **WHEN** a test asserts that an event did not occur
- **THEN** the test establishes the observation boundary and demonstrates the observer detects a known instance of that event

#### Scenario: Unexpected refusal surfaces instead of timing out

- **WHEN** a reply or error outside the expected set arrives during a bounded exchange
- **THEN** the test fails immediately under the single operation deadline with the underlying refusal preserved

### Requirement: Resource ownership and bounded cleanup

Guides SHALL require each spawned process, file, lock, and socket in a test to have a named owner responsible for closing, stopping, and reaping it, including after failure or cancellation. Cleanup SHALL be bounded at the blocking operation. A caller timeout SHALL NOT be treated as proof that a child exited; an unknown outcome SHALL be reported as unresolved.

#### Scenario: Cleanup runs on the failure path

- **WHEN** a test fails after spawning a child process
- **THEN** the owning fixture still stops and reaps the child within its cleanup bound, or reports the outcome unresolved

### Requirement: Immutable fixtures, child-scoped state, and controlled diagnosis

Guides SHALL require executable fixtures to stay immutable: generated scripts SHALL be passed as data to an installed interpreter unless direct execution is the contract, and deliberate writer overlap SHALL use an independent disposable copy in an isolated process. Environment and working directory SHALL be passed to the child rather than mutated globally where avoidable; a lock SHALL be described as protecting only cooperating actors within its scope. Diagnosis SHALL vary one factor under otherwise matched conditions, confirm each arm reached the relevant phase, and separate reproducing a mechanism from attributing an earlier failure.

#### Scenario: Writer overlap isolated on a private copy

- **WHEN** a test deliberately overlaps a writer with execution
- **THEN** the writable target is an independent disposable copy, not a shared checked-in file, symlink, or hard link

#### Scenario: Blocked setup does not exercise the claim

- **WHEN** a comparison arm never reaches the relevant phase because setup is blocked or the case is skipped
- **THEN** the comparison makes no claim about the behavior that phase would have exercised

