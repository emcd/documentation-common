#!/usr/bin/env python3
"""Template update fixtures (task 4.5).

Drives real Copier copy/update cycles against this repository's
template at HEAD, with the upstream template mutated in a scratch
clone between render and update. Scenarios:

- upstream-only: an upstream template change applies cleanly.
- local-only: a consumer edit to a template-owned file and a
  consumer-owned README edit both survive an update that touches a
  different template file.
- conflict: local and upstream edits to the same line surface
  conflict markers with both texts retained (no silent loss).

Run from the repository root: ``python3 tests/update_fixtures.py``.
"""

import pathlib
import subprocess
import sys
import tempfile


def run(args, cwd=None):
    proc = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise AssertionError(
            f"command failed ({proc.returncode}): {args}\n"
            f"stdout:\n{proc.stdout}\nstderr:\n{proc.stderr}")
    return proc


def git_identity(repo):
    run(['git', 'config', 'user.email', 'fixtures@example.invalid'], cwd=repo)
    run(['git', 'config', 'user.name', 'Fixture Runner'], cwd=repo)


def commit_all(repo, message):
    run(['git', 'add', '-A'], cwd=repo)
    run(['git', 'commit', '-q', '-m', message], cwd=repo)


def make_project(work, label):
    repo = pathlib.Path(__file__).resolve().parent.parent
    src = work / f'{label}-src'
    run(['git', 'clone', '-q', str(repo), str(src)])
    git_identity(src)
    proj = work / f'{label}-proj'
    run(['copier', 'copy', '--defaults', '--trust', '--skip-tasks',
         '--vcs-ref', 'HEAD', str(src), str(proj),
         '-d', f'project_name=uf-{label}',
         '-d', 'description=Update fixture project.'])
    run(['git', 'init', '-q'], cwd=proj)
    git_identity(proj)
    commit_all(proj, 'initial render')
    return src, proj


def mutate_upstream(src, relpath, old, new):
    path = src / relpath
    text = path.read_text()
    assert old in text, (relpath, old)
    path.write_text(text.replace(old, new, 1))
    commit_all(src, 'upstream template change')


def update(proj):
    return subprocess.run(
        ['copier', 'update', '--vcs-ref', 'HEAD',
         '--answers-file', '.auxiliary/configuration/copier-answers.yaml',
         '--skip-answered', '--defaults'],
        cwd=proj, capture_output=True, text=True)


def scenario_upstream_only(work):
    src, proj = make_project(work, 'upstream')
    mutate_upstream(
        src, 'template/documentation/index.md.jinja',
        'Structured documentation for',
        'Upstream marker sentence about structured documentation for')
    proc = update(proj)
    assert proc.returncode == 0, (proc.stdout, proc.stderr)
    index = (proj / 'documentation/index.md').read_text()
    assert 'Upstream marker sentence' in index, index[:400]
    print('PASS upstream-only')


def scenario_local_only(work):
    src, proj = make_project(work, 'local')
    maintenance = proj / 'documentation/maintenance.md'
    maintenance.write_text(
        maintenance.read_text() + '\nLocal preservation marker.\n')
    readme = proj / 'README.md'
    readme.write_text(readme.read_text() + '\nConsumer readme marker.\n')
    commit_all(proj, 'consumer edits')
    mutate_upstream(
        src, 'template/documentation/index.md.jinja',
        'Structured documentation for',
        'Upstream marker sentence about structured documentation for')
    proc = update(proj)
    assert proc.returncode == 0, (proc.stdout, proc.stderr)
    assert 'Local preservation marker.' in maintenance.read_text()
    assert 'Consumer readme marker.' in readme.read_text()
    assert 'Upstream marker sentence' in (
        proj / 'documentation/index.md').read_text()
    print('PASS local-only')


def scenario_conflict(work):
    src, proj = make_project(work, 'conflict')
    maintenance = proj / 'documentation/maintenance.md'
    text = maintenance.read_text()
    assert text.startswith('# Maintenance')
    maintenance.write_text(text.replace(
        '# Maintenance', '# Maintenance (local edit)', 1))
    commit_all(proj, 'local heading edit')
    mutate_upstream(
        src, 'template/documentation/maintenance.md.jinja',
        '# Maintenance', '# Maintenance (upstream edit)')
    proc = update(proj)
    merged = maintenance.read_text()
    assert '<<<<<<<' in merged, (proc.returncode, proc.stdout, proc.stderr)
    assert 'local edit' in merged and 'upstream edit' in merged, merged[:600]
    print('PASS conflict (markers surfaced, no silent loss)')


def main():
    with tempfile.TemporaryDirectory() as td:
        work = pathlib.Path(td)
        scenario_upstream_only(work)
        scenario_local_only(work)
        scenario_conflict(work)
    print('ALL UPDATE FIXTURES PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
