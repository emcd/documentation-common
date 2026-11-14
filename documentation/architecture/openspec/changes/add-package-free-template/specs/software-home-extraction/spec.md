## ADDED Requirements

### Requirement: Extraction inventory recorded before any move

Each extraction SHALL record a complete inventory before any code moves: installed command and module names, packaged resources, dependent workflows, installers, pins and template inputs, documentation links, and trusted-publisher identities.

#### Scenario: Inventory precedes the move

- **WHEN** a package extraction is proposed
- **THEN** a reviewed inventory exists covering commands, modules, resources, workflows, pins, links, and publisher identities before any file moves

### Requirement: Interface preservation verified before cutover

Pre-cutover staged evidence SHALL exercise installed artifacts, resources, CLI entry points, imports, generate/consume outputs, and workflow/installer references against the new home; every inventoried interface SHALL resolve identically or appear as an explicitly accepted break, and cutover SHALL be blocked otherwise. A post-cutover receipt SHALL confirm the same interface set against the live new home. Recorded breaks require reviewed, operator-approved acceptance.

#### Scenario: Staged interface evidence gates cutover

- **WHEN** staged pre-cutover evidence is exercised and an inventoried interface neither resolves nor appears as an accepted break
- **THEN** cutover is blocked until the interface resolves or the break is explicitly accepted

#### Scenario: Post-cutover receipt confirms the interface set

- **WHEN** cutover completes
- **THEN** a post-cutover receipt confirms the inventoried interface set against the live new home

### Requirement: Per-move stop and rollback criteria

Each move SHALL define stop criteria that halt execution with no partial promotion, and rollback criteria naming retained good sources and artifacts with coordinated old/new publishing authorization. Git refs and pins are reversible; registry history is not — registry moves SHALL record pre-authorized acceptance of that asymmetry. Credential identities and permissions SHALL be inventoried; secret values SHALL never be recorded.

#### Scenario: Failed move stops without partial promotion

- **WHEN** a move violates its stop criteria mid-execution
- **THEN** execution halts with no partial promotion and rolls back to retained good sources under the coordinated old/new publishing authorization

### Requirement: Registry-side moves gated separately

Publishing identity changes (repository moves affecting registry records, trusted publishers, or install URLs) SHALL require explicit operator approval plus registry-side registration, never a silent rename.

#### Scenario: No silent publishing-identity change

- **WHEN** a package move would change its registry record, trusted publisher, or install URL
- **THEN** the move is blocked until operator approval and registry-side registration are both recorded
