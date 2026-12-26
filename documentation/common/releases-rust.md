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

<a id="releases-rust"></a>
# Releases (Rust)

This guide provides Rust-specific release commands and workflows.
For language-neutral release principles, see the
[release guide](releases.md).

The project follows [semantic versioning](https://semver.org/) for
releases. The single version source is Cargo, shaped by the rendered
template options: an isolated crate uses its `[package]` version,
while only a real workspace uses the inherited `[workspace.package]`
version (`version.workspace = true`). Bump that one field, refresh
the tracked lockfile root version (see the bump steps below), review
the lock diff, and include lock changes in the same commit. There is
no separate version tool to synchronize. The release tag is
`v<version>` and must match that field exactly.

<a id="release-process"></a>
## Release Process

<a id="alpha-checkpoint"></a>
### Alpha Checkpoint

For alpha checkpoint releases on the primary development branch
(`master`):

1.  **Pre-Release Quality Check**: Run local quality assurance to catch
    issues early, mirroring the tester gates: formatting, clippy with
    warnings denied, build, tests, and doctests for library crates.

    Also, ensure the changelog entry for the checkpoint is present
    under `[Unreleased]` in `CHANGELOG.md`. The version bump commit
    also moves those entries into a new `X.Y.Z-alpha.N` version
    section, the manual equivalent of a changelog build for the
    alpha version; entries left under `[Unreleased]` would silently
    accumulate into the final release section.

2.  **Version Bump**: Set the single version field to the next alpha
    and commit:

        # Edit the one version field in Cargo.toml to X.Y.Z-alpha.N.
        cargo check --offline
        git add Cargo.toml Cargo.lock
        git commit -am "Version: X.Y.Z-alpha.N"

    Review the `Cargo.lock` diff before committing: it should carry
    the refreshed root version without unrelated dependency updates.
    Include tracked lock changes in the bump commit; a version edit
    without a refreshed lock fails locked builds.

3.  **Push Branch and Quality Assurance**: Record the branch and
    commit, push, and monitor only the QA push run for that exact
    commit:

        branch="master"
        sha="$(git rev-parse HEAD)"
        git push --no-follow-tags origin "$branch"

    If the branch push fails, stop for human direction. The
    `--no-follow-tags` flag is required on every branch and tag push in
    this guide so a clone with `push.followTags` enabled cannot
    transfer reachable tags before QA or carry extra tags along.

    Wait ~10 seconds for GitHub to trigger the workflow, then positively
    select the QA push run for that branch and commit (time is only a
    secondary check, never identity). Release branches produce push
    runs; feature branches surface as pull-request runs, and the same
    commit can have both visible, so match the event for the branch
    being tagged:

        gh run list --workflow=qa --branch "$branch" --event push --commit "$sha" --limit 5 --json databaseId,headSha,headBranch,event,status,conclusion,url

    Stop for human direction on a missing or ambiguous match, a query
    error, or any run whose head SHA, branch, or event does not match
    the pushed commit. Watch the selected run:

        gh run watch <qa-run-id> --compact --interval 30 --exit-status

    Then verify the watched run explicitly before proceeding:

        gh run view <qa-run-id> --json status,conclusion,headSha,headBranch,event

    Require status completed and conclusion success with head SHA,
    branch, and push event matching the pushed commit. On nonzero
    exit, a failed verification, or a mismatched run, fetch failed logs
    (`gh run view <qa-run-id> --log-failed`) and stop for human
    direction.

4.  **Alpha Tag**: Only after QA passes, record the tag, create it on
    the verified commit, verify it, and push only its full ref:

        tag="vX.Y.Z-alpha.N"  # Must match the edited Cargo.toml version exactly.
        git tag -s -m "Alpha checkpoint ${tag}." "$tag" "$sha"

    If tag creation fails (for example, the tag already exists on an
    older commit), stop for human direction. Do not run the push line.
    Establish the tag target before pushing:

        test "$(git rev-parse "refs/tags/$tag^{commit}")" = "$sha"

    If the tag does not resolve to the QA-verified SHA, stop for human
    direction. Push only the intended tag ref:

        git push --no-follow-tags origin "refs/tags/$tag"

    If the push fails, stop for human direction before advancing. Note
    that an alpha tag push can be a real publish, scoped by the rendered
    template options: crates.io upload only runs when publication is
    enabled, GitHub assets only for executable shapes with publication
    enabled, and documentation production only when documentation is
    enabled. Where those options are on, crates.io accepts the semver
    prerelease, GitHub assets ship under the alpha tag, and documentation
    production treats it as an alpha track; a successful release
    workflow run alone does not prove disabled publishers executed.
    There is no
    fragment gate and no automated cleanup or next-alpha loop; the
    next alpha is another manual bump. For a checkpoint rehearsal
    without publishing, dispatch the `release` workflow instead:
    manual dispatch defaults to dry-run test-build only, and
    publishing via dispatch additionally requires an explicit
    `dry-run=false` on a tag ref.

5.  **Monitor Release**: Identify the release workflow run for the
    exact pushed tag ref and require its successful completion:

        gh run list --workflow=release --branch "$tag" --event push --commit "$sha" --limit 5 --json databaseId,headSha,headBranch,event,status,conclusion,displayTitle,url

    Stop for human direction on a missing or ambiguous match or a query
    error. A run matching only SHA and push event is not sufficient:
    two tags can point at the same commit, so an older tag's green run
    must never authorize advancing. Watch the selected run:

        gh run watch <release-run-id> --compact --interval 30 --exit-status

    Then verify the tag identity explicitly from the run itself:

        gh run view <release-run-id> --json status,conclusion,headSha,headBranch,event,displayTitle

    Require status completed and conclusion success with head SHA and
    push event matching the tagged commit, plus positive tag evidence:
    headBranch equals the pushed tag. If the tag identity cannot be
    verified from the run, stop for human direction. On nonzero exit, a
    failed verification, or a mismatched run, fetch failed logs and stop
    for human direction.

<a id="pre-release-quality-check"></a>
### Pre-Release Quality Check

Run local quality assurance before any release process:

    git status && git pull origin master

Run the project's configured local hooks and mirror the tester gates
locally where the project supports it. Also, ensure the changelog
entries for the release are complete under `[Unreleased]`.

<a id="initial-release-candidate"></a>
### Initial Release Candidate

1.  **Branch Setup**: Checkout `master` branch and ensure it's up to date:

        git checkout master
        git pull origin master

2.  **Create Release Branch**: Checkout new release branch:

        git checkout -b release-<major>.<minor>

3.  **Version Bump**: Set the single version field to the release
    candidate prerelease and commit:

        # Edit the one version field in Cargo.toml to X.Y.Z-rc.N.
        cargo check --offline
        git add Cargo.toml Cargo.lock
        git commit -am "Version: <version>"

    Review the lock diff and include tracked lock changes in the bump
    commit, as in the Alpha Checkpoint bump.

4.  **Push Branch and Quality Assurance**: Record the actual release
    branch and commit, push it, and monitor only the QA push run for
    that exact commit:

        branch="release-<major>.<minor>"
        sha="$(git rev-parse HEAD)"
        git push --no-follow-tags origin "$branch"

    If the branch push fails, stop for human direction. Then follow the
    Alpha Checkpoint selection, watch, and explicit verification steps
    with that branch and SHA. Stop on any missing, ambiguous,
    mismatched, or non-success result.

5.  **Tag Release Candidate**: Only after QA passes, record the tag,
    create the signed tag on the verified commit, verify it resolves
    to that SHA, and push only its full ref, following the Alpha
    Checkpoint tag steps.

6.  **Monitor Release**: Identify the release workflow run for the
    exact pushed tag ref and require its successful completion before
    advancing, following the Alpha Checkpoint monitoring steps.

7.  **Setup Next Development Cycle**: Return to `master`, bump the
    version field to the next minor alpha, and commit:

        git checkout master
        # Edit the one version field in Cargo.toml to next X.Y.Z-alpha.1.
        cargo check --offline
        git add Cargo.toml Cargo.lock
        git commit -am "Start of development for release <next-version>."

    Then push `master`, pass the QA gate on that commit, and create
    the next alpha tag by following the Alpha Checkpoint push, QA,
    tag, and monitoring steps with `branch="master"`.

<a id="final-release"></a>
### Final Release

1.  **Branch Setup**: Checkout and update the release branch:

        git checkout release-<major>.<minor>
        git pull origin release-<major>.<minor>

2.  **Version Finalization**: Set the single version field to the
    final release version and commit:

        # Edit the one version field in Cargo.toml to X.Y.Z.
        cargo check --offline
        git add Cargo.toml Cargo.lock
        git commit -am "Version: <version>"

    Review the lock diff and include tracked lock changes in the bump
    commit, as in the Alpha Checkpoint bump.

3.  **Changelog Generation**: Move the `[Unreleased]` entries into the
    new version section of `CHANGELOG.md` and commit.

4.  **Push Branch and Quality Assurance**: Record the actual release
    branch and commit, push it, and monitor only the QA push run for
    that exact commit:

        branch="release-<major>.<minor>"
        sha="$(git rev-parse HEAD)"
        git push --no-follow-tags origin "$branch"

    If the branch push fails, stop for human direction. Then follow the
    Alpha Checkpoint selection, watch, and explicit verification steps
    with that branch and SHA.

5.  **Release Tag**: Only after QA passes, record the tag, create the
    signed tag on the verified commit, verify it resolves to that SHA,
    and push only its full ref, following the Alpha Checkpoint tag
    steps.

6.  **Monitor Release**: Identify the release workflow run for the
    exact pushed tag ref and require its successful completion before
    advancing, following the Alpha Checkpoint monitoring steps.

7.  **Master Integration**: Cherry-pick the changelog commit (and any
    non-version release fixes) back to `master`. Do **not** cherry-pick
    the final version commit: `master` already carries the next minor
    alpha version, and replaying the release-branch version would
    conflict or roll the development version back:

        git checkout master
        git pull origin master
        git cherry-pick <changelog-commit-hash>
        git push --no-follow-tags origin master

    Afterwards verify `master` still carries its next-alpha version
    field and a matching refreshed `Cargo.lock` (refresh and include
    lock changes in the integration commit if the cherry-pick touched
    either). Use `git log --oneline` on the release branch to identify
    commit hashes.

<a id="postrelease-patch"></a>
### Postrelease Patch

1.  **Branch Setup**: Checkout and update the release branch:

        git checkout release-<major>.<minor>
        git pull origin release-<major>.<minor>

2.  **Patch Development**: Develop and test patch against branch. Add
    the changelog entry under `[Unreleased]` and commit changes.

3.  **Pre-Patch Validation**: Run quality checks to catch issues early.
    Fix any linting or formatting errors before proceeding.

4.  **Version Bump**: Set the single version field to the patch
    version and commit:

        # Edit the one version field in Cargo.toml to the patch X.Y.Z.
        cargo check --offline
        git add Cargo.toml Cargo.lock
        git commit -am "Version: <version>"

    Review the lock diff and include tracked lock changes in the bump
    commit, as in the Alpha Checkpoint bump.

5.  **Changelog Generation**: Move the `[Unreleased]` entries into the
    patch version section of `CHANGELOG.md` and commit.

6.  **Push Branch and Quality Assurance**: Record the actual release
    branch and commit, push it, and monitor only the QA push run for
    that exact commit:

        branch="release-<major>.<minor>"
        sha="$(git rev-parse HEAD)"
        git push --no-follow-tags origin "$branch"

    If the branch push fails, stop for human direction. Then follow the
    Alpha Checkpoint selection, watch, and explicit verification steps
    with that branch and SHA.

7.  **Patch Tag**: Only after QA passes, record the tag, create the
    signed tag on the verified commit, verify it resolves to that SHA,
    and push only its full ref, following the Alpha Checkpoint tag
    steps.

8.  **Monitor Release**: Identify the release workflow run for the
    exact pushed tag ref and require its successful completion before
    advancing, following the Alpha Checkpoint monitoring steps.

9.  **Master Integration**: Cherry-pick the patch and changelog
    commits back to `master`, excluding the patch version bump commit,
    so `master` keeps its own development version and matching lock
    state:

        git checkout master
        git pull origin master
        git cherry-pick <patch-commit-hash>
        git cherry-pick <changelog-commit-hash>
        git push --no-follow-tags origin master

    Afterwards verify `master` still carries its development version
    field and a matching refreshed `Cargo.lock` (refresh and include
    lock changes if the cherry-pick touched either). Use
    `git log --oneline` on the release branch to identify commit
    hashes. Resolve any conflicts as necessary during cherry-picking.

<a id="changelog-entries"></a>
## Changelog Entries

The project maintains `CHANGELOG.md` in Keep a Changelog format. Add
entries under `[Unreleased]` as changes land; at release time, move
them into the new version section. Entries are concise and
user-centered: start with a capital, end with a period, lead with a
present-tense imperative or a plain noun phrase, group by the
template's category headings (Added, Changed, Deprecated, Removed,
Fixed, Security), and focus on the what and why. There are no news
fragments and no requirement identifiers in Rust changelogs.

<a id="examples"></a>
### Examples

Added:

``` markdown
- Add support for streaming responses without buffering.
```

Fixed:

``` markdown
- Fix retry handling so transient failures surface promptly.
```
