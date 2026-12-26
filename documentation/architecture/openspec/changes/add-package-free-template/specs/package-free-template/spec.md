## ADDED Requirements

### Requirement: Neutral package-free template shape

The template SHALL scaffold a project with structured Sphinx documentation, Copier answers support, and validation wiring, and SHALL contain no developed or distributed software: no library sources, no binary targets, no package publish jobs or credentials.

#### Scenario: Fresh render builds docs without a project package

- **WHEN** a consumer renders the template with default answers
- **THEN** the rendered tree builds its docs site successfully without installing or importing any project package

#### Scenario: Rendered tree carries no publish surface

- **WHEN** a consumer renders the template with any answers matrix entry
- **THEN** the rendered tree contains no package publish job, registry credential, wheel/crate artifact, or binary target

### Requirement: Single default docs toolchain

The template SHALL declare ONE default docs toolchain with locked dependencies and a single documented local entrypoint, and CI SHALL resolve the same locked dependencies. Variants SHALL NOT be maintained as parallel toolchains.

#### Scenario: Same entrypoint locally and in CI

- **WHEN** docs are built locally and in CI from the same rendered tree
- **THEN** both use the same documented entrypoint and the same locked dependency set

### Requirement: Answers-level variance only

Consumer differences SHALL be expressed through Copier answers files and named render fixtures, not through template forks or per-consumer conditional branches in template logic.

#### Scenario: Consumer class renders from answers

- **WHEN** each named consumer class renders with its answers profile
- **THEN** every render completes and the base contract (owned/merged/preserved file sets) holds for each

### Requirement: Reviewed ownership and extension contract

The base template SHALL publish a reviewed ownership and extension contract declaring owned, merged, and preserved file sets, sole-base answer-file provenance (one unsuffixed base answers file per root, selected in place of the language base templates, with only the secondary agents overlay coexisting), and ownership of docs-env, workflow, and agents configuration files. Template authoring SHALL NOT proceed without the reviewed contract.

#### Scenario: Authoring gated on contract

- **WHEN** template authoring is proposed without a reviewed ownership and extension contract
- **THEN** authoring is blocked until the contract is reviewed

#### Scenario: Alternative base selection

- **WHEN** a project not tied to Python or Rust renders this template
- **THEN** it records the unsuffixed base answers file for this template and receives no product base template answers file alongside it

### Requirement: Update fixtures including conflicts

The template SHALL provide update fixtures covering local-only edits, upstream-only edits, and conflicting edits; conflicting edits SHALL surface conflicts explicitly with no silent loss.

#### Scenario: Conflicting edit surfaces conflict

- **WHEN** a local-only edit and an upstream edit touch the same region during a template update
- **THEN** the update surfaces the conflict for explicit resolution instead of silently overwriting either side

### Requirement: Shared-docs URL contract compliance

Rendered documentation SHALL link the common guides through the canonical versioned URLs (floating `v1` line) with stable anchor IDs, and SHALL include no copied standards content and no fake package or autodoc imports for common guides.

#### Scenario: Rendered links target canonical common URLs

- **WHEN** a rendered site references a common guide
- **THEN** the link targets the canonical versioned URL with a verified anchor, and Intersphinx (where configured) resolves against the real common `objects.inv`

### Requirement: Consumer-owned file preservation on update

Template updates SHALL preserve consumer-owned files (project-owned docs and toctrees, custom gates, agents configuration) as declared by the base contract's owned/merged/preserved file sets.

#### Scenario: Update preserves consumer files

- **WHEN** a rendered project applies a template update
- **THEN** files in the preserved set are untouched and files in the merged set merge without loss
