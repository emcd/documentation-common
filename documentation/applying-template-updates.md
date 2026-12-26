# Applying Template Updates

This guide covers setting up, migrating to, and updating projects
under the package-free Copier template owned by
`documentation-common`. It is template-owned: corrections land here,
not in per-project files.

The template is an alternative base template, selected instead of a
language base template for projects that develop no software. Exactly
one base template answers for a root at any time, recorded in the
sole unsuffixed base answers file at
`.auxiliary/configuration/copier-answers.yaml`.

## Principles

1. **Accept structure from the template; preserve project content.**
   The template owns the docs-only `pyproject.toml` shape, the Sphinx
   configuration, the starter index and maintenance guide, and the
   hooks wiring. The project owns its guide content, its architecture
   specs, its root `README.md` and `CHANGELOG.md` (seeded once, then
   preserved), its existing `LICENSE.txt`, `.editorconfig`, and
   `.gitattributes` (likewise seeded once, then preserved), its
   workflows and publisher configuration, and any agent or coder
   configuration.
2. **Conflicts are normal and visible.** `copier update` performs a
   three-way merge. Overlapping changes surface as conflict markers,
   never silent overwrites — except `_skip_if_exists` paths
   (`README.md`, `CHANGELOG.md`, `LICENSE.txt`, `.editorconfig`,
   `.gitattributes`), which are preserved as-is. Resolve every
   marker before committing. A first copy over an existing tree has
   no merge: template-owned paths are overwritten, so the migration
   sections below make the checkpoint diff review and the deliberate
   ignore-file union explicit steps.
3. **Never hand-edit the answers file.** It is overwritten by Copier.
   Drive answers with a data file copied outside the tree, plus
   `--skip-answered` on update, and copy from the remote template
   source (`gh:emcd/documentation-common`), tracking the latest
   release unless a pinned `--vcs-ref` was explicitly requested.
4. **Reinstall hooks after copying or updating.** Git hooks live in
   `.git`, not in the tree. Run `pre-commit install -c
   .auxiliary/configuration/pre-commit.yaml` so hook types land.

## Setting Up a New Project

- Start from a clean work branch with a clean tree.
- Copy the template from the remote source, answering the minimal
  questionnaire (project name, description, documentation major,
  owner, author, year, optional mascot glyph).
- Review the full rendered diff file by file.
- Generate the committed lockfile with `uv lock`; the template ships
  no lock because the lock names the project.
- Install the hooks (Principle 4) and build the documentation with
  the locked entrypoint in the rendered maintenance guide; the build
  must complete with zero warnings.
- Commit with the template ref recorded in the message.

## Migrating from Ad-Hoc Files

This path covers roots whose documentation scaffold was assembled by
hand and which have no selected base template — for example the
`rust-project-common` project root, migrating the project, not the
template tree it manages. This repository's own self-migration onto
its template is deferred to a later, separately decided step and is
not an adoption example here.

1. Checkpoint: commit the pre-migration tree so the starting state
   is restorable.
2. Inventory the current surface: the docs environment definition
   (for example a Hatch develop environment), the Sphinx version
   source, hooks configuration location, root `README.md` and
   `CHANGELOG.md`, publisher configuration and workflows, and the
   documentation content to preserve.
3. Render the template over the tree from the remote source with
   the project's identity answers. Existing `README.md`,
   `CHANGELOG.md`, `LICENSE.txt`, `.editorconfig`, and
   `.gitattributes` are preserved untouched, so the existing
   license and its copyright holder survive coherently; everything
   else template-owned takes the template form after diff review.
4. Reconcile the ignore files deliberately: a first copy overwrites
   `.gitignore` and `.auxiliary/.gitignore` with the template lines.
   Against the checkpoint, review every consumer ignore line and
   retain it alongside the template lines (union, never silent
   loss); the scratch entries stay present. If the seeded LFS
   filters in `.gitattributes` are kept or adopted for a fresh
   root, Git LFS must be installed (`git lfs install`) first.
5. Carry project-owned documentation forward deliberately: keep
   every existing guide, and add its toctree entry to the rendered
   `index.md` when the starter index replaces an ad-hoc one.
6. Retire the superseded ad-hoc machinery: remove the old docs
   environment and its scripts, any root-level
   `.pre-commit-config.yaml` (the fleet path under `.auxiliary/` is
   the only wiring), and any second version source. The
   `[project]` table in `pyproject.toml` is the single version
   source from here on.
7. Pass the publication gate before adopting: this template renders
   no publication surface, and adoption is sound only for a root
   that does not need publication, or once an owned reusable
   publisher exists. Keeping existing publisher configuration or a
   caller in the tree does not satisfy the gate — files preserved
   untouched are not a publishing path. The cutover itself is a
   separately gated move (staged proof, Tier-1/Tier-2 review, and
   explicit operator approval per move).
8. Regenerate and commit `uv.lock`, reinstall the hooks, and
   rebuild the documentation locked with zero warnings.

## Migrating from a Python-Template-Based Project

This path covers roots currently based on `python-project-common`
— the `python-project-common` and `agents-common` project roots —
once package extraction retires their product-shaped
`pyproject.toml` and documentation scaffold. Retirement and the
base switch may land in the same reviewed change, provided exactly
one base template answers for the root thereafter and the bases
never alternate; dual-base co-residence is not a supported mode.
The Python lane confirms this sequencing for the
`python-project-common` root; the `agents-common` root ordering
remains the Agents Owner's gate. Mechanically the changes ride
together: the re-render below overwrites `pyproject.toml` and the
docs scaffold, and the extraction deletions land in the same
reviewed change. The publication gate from the ad-hoc path applies
here too: the switch is sound only when the root does not need
publication, or once an owned reusable publisher exists; snapshots
kept in-tree are not a publishing path. The cutover is a separately
gated move (staged proof, Tier-1/Tier-2 review, and explicit
operator approval per move).

1. Checkpoint: commit the pre-switch tree and record the old
   template ref from the current answers file.
2. Prepare migrated identity answers in a data file outside the
   tree: project name, description, documentation major, GitHub
   owner, author, year, and mascot glyph carry over; product-only
   answers (distribution and package names, Python version axes,
   product toggles) are dropped, not carried. Python-based projects
   carry no `documentation_major` answer — their links hardcode the
   `v1` line, so the target default `1` is correct unless the copy
   chooses otherwise. The Python-side `author_email` answer drops
   silently; the target asks no counterpart.
3. Run a Copier copy (not update) from
   `gh:emcd/documentation-common` over the tree, supplying the
   migrated answers. Copy semantics matter: no three-way merge
   protects template-owned paths (`pyproject.toml`,
   `documentation/conf.py` and `index.md`, the maintenance guide,
   the pre-commit configuration, and the standard root files), so
   the full-diff review is the only safeguard — do not rely on
   merge conflicts appearing. The base answers file stays at the
   same sole unsuffixed path, its recorded source changes to this
   template, and there is never a second base answers file. The
   suffixed agents overlay answers file, when present, is untouched
   by this switch.
4. Preserve project-owned files: the root `README.md` (including
   catalog and badge blocks), `CHANGELOG.md`, `LICENSE.txt`,
   `.editorconfig`, and `.gitattributes` survive via
   `_skip_if_exists`; the ignore files are overwritten by the copy
   and must be deliberately unioned against the checkpoint (every
   consumer ignore line retained beside the template lines); guide
   content and architecture specs are
   untouched, with customized index entries carried into the
   rendered starter `index.md`; consumer-owned custom gates under
   `.github/workflows/local--*.yaml` are preserved untouched (this
   template renders no workflows); shared workflow files rendered
   by the Python template stay in-tree as consumer-owned snapshots
   whose reusable refs keep resolving, unmanaged by the target;
   `data/` resources and remaining `sources/` product code are
   preserved, not rendered by the target; publisher configuration
   and agent and coder configuration are untouched. The pre-commit
   configuration is re-rendered by this switch; its fixup-guard pin
   stays continuous at exact rev `v1.0.0` on both bases.
5. Refresh the lock (`uv lock`), reinstall the hooks, and rebuild
   the documentation locked with zero warnings. Commit with the
   new template ref recorded, naming the switch from the old base.

## Standard Update

For a project already on this template:

```sh
copier update \
    --answers-file .auxiliary/configuration/copier-answers.yaml \
    --skip-answered \
    --defaults
```

A bare update selects the latest template tag; pin `--vcs-ref` only
when a specific version was explicitly requested. Do not pass
`--quiet`: the post-update banner carries conflict and follow-up
notices. Verify the recorded `_commit` names the intended tag
afterwards, resolve every conflict marker, refresh `uv.lock` when
`pyproject.toml` changed, reinstall the hooks, and rebuild the
documentation locked.

## Checklists

First copy:

- Clean work branch, clean tree; checkpoint committed when
  migrating an existing root.
- Remote template source; identity answers ready.
- Review the full diff file by file; restore project-owned files.
- `uv lock`; install hooks; locked documentation build clean.
- Commit with the template ref recorded in the message.

Update:

- Clean tree; note the template ref being updated from and to.
- Run the standard update; resolve all conflict markers.
- Refresh the lock when `pyproject.toml` changed; reinstall hooks.
- Rebuild the documentation locked; commit.

## Rollback

Rollback undoes an uncommitted copy or update only; for a committed
one, revert with a new history-preserving commit instead.

1. Ensure the checkpoint commit from before the run exists.
2. Inventory with `git status`: modified tracked files, staged
   changes, and new untracked files are all expected.
3. Unstage without touching the worktree: `git reset`.
4. Restore tracked files from the checkpoint, including the
   answers file when one existed before: `git restore --source
   <checkpoint> -- .` (or `git checkout -- .`).
5. Remove only run-generated untracked files, each reviewed by
   path. Never run a broad clean: pre-existing user work must
   survive.
6. Re-validate hooks and the documentation build before
   recommitting.

## Fixup Guard Hook

Generated projects ship a pre-push guard consumed from
`emcd/git-hooks-common` at exact rev `v1.0.0` (the
`check-fixup-push` hook, wired first among the hook repos; no
vendored script copy) that refuses pushes introducing `fixup!`,
`squash!`, or `amend!` commits to `master` or `release-*`
branches. Its guarantee is the update pre-commit presents: an
ordinary update to an existing protected ref whose old object is
locally known checks old..new; creations, missing old objects, and
later updates in a multi-ref push are stated limits, not coverage.
Tags and feature/review branches are exempt, where unsquashed
stacks legitimately live until approval. The guard is an early
warning at the push boundary, not a server-side gate: `--no-verify`
bypasses it, and branch protection remains the authoritative
control. Never repoint the hook at a floating ref; release bumps
arrive only through template syncs.

## README and Mascot Glyph

The template seeds `README.md` for fresh projects only. Because it
is `_skip_if_exists`, updates never rewrite an existing consumer
README, so later `description` or `mascot_glyph` answer changes do
not re-render the blurb in place; edit the consumer-owned README
directly instead. The `mascot_glyph` answer (default empty)
prefixes the seeded blurb when set: the blurb line renders as
`<glyph> **<description>**`, while the `pyproject.toml`
description always stays plain text. Omitting the description
renders no blurb line and no lone glyph. To remove a glyph from a
seeded README, delete it in the README itself.
