## 1. Generic QA gate in releases.md

- [x] 1.1 Extend Pre-Release Quality Gate with push-first exact-commit run selection, explicit completed/success requirement, and fail-closed stops
- [x] 1.2 Mirror verified-SHA tag-target checks in Branching and Tagging
- [x] 1.3 Insert the same gate between patch validation and patch tagging in Patch Releases

## 2. Verification

- [x] 2.1 Sphinx build with zero warnings and anchor check on the touched guide (no heading or anchor changes)

## 3. Rust overlay

- [x] 3.1 Author releases-rust.md mirroring the Python structure with Rust specifics from the Rust Template Owner
- [x] 3.2 Wire the overlay through releases.md references, site index toctree, and contribution overlay list

## 4. Python alpha alignment

- [x] 4.1 Align Alpha Checkpoint run selection, verification, tagging, and single-ref pushes with the exact-commit gate
- [x] 4.2 Separate the next-cycle development marker push from the branch push; never bulk-push tags
