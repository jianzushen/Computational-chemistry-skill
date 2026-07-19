# Changelog

All notable changes to Computational Chemistry Skill are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Reserved section for changes after version 1.0.0.

## [1.0.0] - 2026-07-19

### Added

- Staged computational-chemistry workflow covering scientific planning, model design, formal input preparation, result analysis, manuscript drafting, and project delivery.
- Human-in-the-loop browser review with independent pages for each blocking stage.
- Review decisions bound to `request_id`, `stage`, and SHA-256 `content_hash`.
- Structured plan editor for ordinary users and an advanced JSON mode for technical users.
- Version history and natural-language comparison of scientific scope, workload, evidence chain, result impact, and risk.
- Guidance for bulk, surface, defect, adsorption, interface, electronic-structure, charge, bonding, molecular-dynamics, and related computational tasks.
- Separation between planned parameters and parameters extracted from actual user-run calculations.
- Numbered data-processing tutorials and evidence-oriented analysis of user-provided processed data.
- Manuscript method drafting from actual input, output, log, structure, software, and version records.
- Open-source reproduction and migration suggestions while preserving the truthful provenance of non-open-source calculations.
- Repository documentation, dependency declarations, citation metadata, contribution guidance, and issue templates.

### Safety and scientific boundaries

- Production calculations and remote scheduler jobs remain user-executed.
- Static validation is not treated as proof of numerical convergence or scientific correctness.
- Browser closure, timeout, server exit, stale decisions, and hash mismatches are never interpreted as approval.
- Credentials, private keys, license files, and sensitive cluster configuration are excluded from normal project inputs.

[Unreleased]: https://github.com/jianzushen/Computational-chemistry-skill/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/jianzushen/Computational-chemistry-skill/releases/tag/v1.0.0
