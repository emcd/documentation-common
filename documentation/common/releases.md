<!--
  Licensed under the Apache License, Version 2.0 (the "License");
  you may not use this file except in compliance with the License.
  You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an "AS IS" BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  See the License for the specific language governing permissions and
  limitations under the License.
-->

<a id="releases"></a>
# Releases

This guide defines language-neutral release expectations and lifecycle
checkpoints. For language-specific release commands and mechanics, see
the [Python release guide](releases-python.md) and the
[Rust release guide](releases-rust.md).

The project follows [semantic versioning](https://semver.org/) for release
versioning.

<a id="release-lifecycle"></a>
## Release Lifecycle

Plan releases as explicit phases:

1. **Preparation**: Confirm branch hygiene, quality gates, and pending release
   notes.
2. **Candidate**: Produce a release candidate and validate artifacts.
3. **Finalization**: Promote candidate to final release and publish.
4. **Follow-Up**: Clean up release metadata and merge release-only changes back
   into the main development line.

<a id="pre-release-quality-gate"></a>
## Pre-Release Quality Gate

Before creating or promoting a release candidate:

- Ensure the branch is current and clean.
- Run the project's full validation workflow.
- Confirm release notes/changelog entries are complete.
- Confirm automation credentials and publishing workflows are healthy.

Local validation alone never authorizes a tag. Before creating any
release tag, pass the exact-commit QA gate:

1. Record the release branch and exact commit to be tagged.
2. Push the branch.
3. Positively identify the governing QA workflow's push run for that
   branch and head SHA. A later green run for another branch, another
   commit, or another event never substitutes; creation time is at
   most a secondary check, never identity. Language overlays name the
   concrete workflow and selection spelling.
4. Watch that run to completion and verify it explicitly: status
   completed, conclusion success, and head SHA, branch, and push
   event matching the pushed commit.

Stop for human direction on a missing or ambiguous matching run, a
query error, any mismatch, or any non-success conclusion. Only after
the gate passes, tag the verified SHA and push only the intended tag
ref. A failed tag creation or push stops the release before any
monitoring or follow-up step.

<a id="branching-and-tagging"></a>
## Branching and Tagging

- Use a stable branching convention for release and patch flows.
- Apply consistent annotated tags for release versions.
- Keep tag names and branch names machine-friendly and predictable.
- Record release metadata in commit history to support traceability.
- Verify each release tag resolves to the QA-verified commit before
  pushing it, and push only the intended `refs/tags/<tag>` ref. If tag
  creation fails, for example because the tag already exists on an
  older commit, stop; never push a same-named tag pointing elsewhere.

<a id="patch-releases"></a>
## Patch Releases

For post-release fixes:

1. Branch from the supported release line.
2. Apply and validate the patch.
3. Update release notes/changelog metadata.
4. Push the patch branch and pass the pre-release QA gate on the exact
   patch commit.
5. Tag and publish the patch release.
6. Integrate patch-only commits back to the primary development branch.

<a id="changelog-discipline"></a>
## Changelog Discipline

- Maintain release notes as part of normal development.
- Keep entries concise and user-centered.
- Describe what changed and why it matters.
- Acknowledge contributors where appropriate.

A changelog entry should generally:

- Start with a capital letter.
- End with a period.
- Use present-tense imperative/subjunctive phrasing in the lead sentence.
- Avoid implementation-only details unless user impact requires them.

<a id="post-release-checklist"></a>
## Post-Release Checklist

After publication:

- Verify release automation completion and artifact availability.
- Clean up temporary release-only metadata.
- Synchronize release branch deltas back to the main branch.
- Update internal tracking for the next development cycle.

<a id="language-specific-overlays"></a>
## Language-Specific Overlays

- [Python release guide](releases-python.md) - Python-specific release
  commands and changelog workflow.
- [Rust release guide](releases-rust.md) - Rust-specific release
  commands and changelog workflow.
