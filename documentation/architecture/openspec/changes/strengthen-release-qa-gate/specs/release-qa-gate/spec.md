## ADDED Requirements

### Requirement: No tag before QA passes on the exact commit

Guides SHALL prohibit creating or pushing a release tag until the governing QA workflow has passed on the exact commit the tag will point at. The release branch SHALL be pushed first, and the qualifying run SHALL be positively identified as that workflow's push run for that branch and head SHA. Time SHALL be at most a secondary check, never identity. The run SHALL be required to complete with a success conclusion explicitly. A missing or ambiguous matching run, a query error, any mismatch of branch, head SHA, or event, or any non-success conclusion SHALL stop the release for human direction. Only the verified SHA SHALL be tagged, and only the intended tag ref SHALL be pushed; a failed tag creation or push SHALL stop the release before monitoring or advancing.

#### Scenario: Another branch's green run does not authorize tagging

- **WHEN** a later green QA run exists for a different branch or a different commit while the release branch's own run is red or absent
- **THEN** tagging is refused until the release branch's exact-commit run completes successfully

#### Scenario: Ambiguous run selection stops the release

- **WHEN** run selection for the release branch and head SHA returns no run, multiple candidate runs, or a run whose branch, head SHA, or event does not match the pushed commit
- **THEN** the release stops for human direction without tagging

### Requirement: Patch releases pass the same gate

Patch flows SHALL apply the same exact-commit QA gate between patch validation and patch tagging. A patch tag SHALL NOT be created or pushed on local validation alone.

#### Scenario: Patch tag waits for branch QA

- **WHEN** a patch is complete and locally validated but the QA run for its exact commit has not completed successfully
- **THEN** the patch tag is not created yet
