# documentation-common

📖 **Common documentation guides for every `emcd/` project** — shared
standards and guidance that downstream repositories link to instead of
copying.

This repository publishes language-neutral standards plus Python, Rust,
and TOML overlays as a versioned documentation site. Projects link the
published guides directly, so shared conventions stay consistent across
the fleet and every project benefits from guide corrections without
vendoring its own copy.

## Key Features ⭐

- **One canonical home** — conduct, contribution, environment, style,
  testing, releases, and nomenclature guidance lives in one place.
- **Versioned, stable links** — each release publishes under its own
  version, with a floating major alias for the newest final release in
  the line, and headings carry stable anchors for deep links.
- **Shared core plus overlays** — language-neutral core guides pair with
  Python, Rust, and TOML overlays, so a project links one base rule and
  its language-specific completion.
- **Compatible by design** — previously published project documentation
  links keep resolving through a compatibility mirror, so existing
  bookmarks and rendered READMEs do not break.

## Usage 💡

Link the published guides from your project's documentation, preferring
the floating major alias so readers land on the newest final release in
the current major line:

```markdown
See the [testing guide](https://emcd.github.io/documentation-common/v1/sphinx-html/common/tests.html)
and the [Python releases guide](https://emcd.github.io/documentation-common/v1/sphinx-html/common/releases-python.html)
for project conventions.
```

When a publication must reproduce byte-for-byte, link the exact version
subtree instead, replacing `v1` above with the release version. Overlay
guides sit beside their neutral counterparts under the same version
prefix, so one link can cite the common rule and its language-specific
completion together.

## Documentation 📚

- Published site: <https://emcd.github.io/documentation-common/>
- Maintainer notes: [maintenance guide](documentation/maintenance.md)
- Release history: [changelog](CHANGELOG.md)

Related template repositories:

- [python-project-common](https://github.com/emcd/python-project-common)
  — Template for Python projects.
- [rust-project-common](https://github.com/emcd/rust-project-common)
  — Template for Rust projects.
- [agents-common](https://github.com/emcd/agents-common)
  — Template for AI-assisted projects.
