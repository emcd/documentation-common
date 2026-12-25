## 1. Toolchain comparison (comparison builds only; no template authoring, no extraction work, no moves)

- [x] 1.1 Build the same docs fixture under a UV-managed locked docs env and a detached Hatch docs env; record lockfile behavior, CI result, and local entrypoint parity
- [x] 1.2 Score both against a fixed scorecard (locked deps, CI green, single entrypoint, no duplication) and record the operator decision for ONE default (UV, 2026-12-22)

## 2. Extraction inventories (read-only; no moves, no registry actions)

- [x] 2.1 Record the emcd-agents inventory (commands, modules, resources, workflows, installers, pins, links, trusted-publisher identities)
- [x] 2.2 Record the emcd-projects inventory (same surface, plus template workflow inputs and 1.62.x release-line continuity)
- [x] 2.3 Record interface-preservation receipts or explicit breaks with migrations for each inventoried interface
- [x] 2.4 Inventory credential identities and permissions (never secret values)

## 3. Homes and owners (external prerequisite, decided outside this proposal)

- [x] 3.1 Confirm recorded homes and owners exist before migration planning (owned outside this change; extraction is a prerequisite for python-project-common and agents-common becoming template consumers) — confirmed by operator 2026-12-25: `python-agentsmgr` produces `emcd-agents`, `doxite` owns the `emcdproj.website` functionality with templates cut over or cutting over, `git-hooks-common` is owned by Git Hooks Owner

## 4. Ownership contract and template authoring (gated: reviewed contract plus chosen toolchain default; no merges, no registry actions)

- [ ] 4.1 Publish the reviewed ownership/extension contract (owned/merged/preserved file sets, answer-file provenance and coexistence with existing templates, docs-env/workflow/agents-file ownership)
- [ ] 4.2 Author the neutral template scaffold (Sphinx site, answers files, validation wiring) with the chosen default toolchain
- [ ] 4.3 Add named render fixtures per consumer class AND update fixtures (local-only, upstream-only, and conflicting edits with surfaced conflicts and no silent loss)
- [ ] 4.4 Verify fresh renders build docs without installing or importing a project package, with no publish surface, and populated outputs byte-identical scoped to exact refs, answers, and output sets
- [ ] 4.5 Verify template update preserves consumer-owned files per the contract, including conflict surfacing
- [ ] 4.6 Verify shared-docs URL compliance against the real inventory (canonical v1 links, objects.inv resolution, no copied standards)

## 5. Review and cutover (gated: staged proof plus Tier-1/Tier-2 review plus operator approval per move; CI evidence is not push or dispatch permission)

- [ ] 5.1 Assemble staged proof per move (pre-cutover interface evidence, rollback plan with retained good sources and artifacts, coordinated old/new publishing authorization)
- [ ] 5.2 Execute moves behind approval; verify populated-output identity and post-cutover receipts per move
