<p align="center"><img src="assets/computational-chemistry-skill-preview.png" alt="Computational Chemistry Skill" width="100%"></p>

# Computational Chemistry Skill

[中文](README.md) · **English**

![Version](https://img.shields.io/badge/version-1.0.0-2563EB) ![License](https://img.shields.io/badge/license-MIT-blue)

Computational Chemistry Skill is a human-in-the-loop workflow for computational chemistry, quantum chemistry, materials, surface, and interface studies. It converts research questions into evidence-oriented plans, supports reviewable model and input preparation, guides analysis of user-returned records, and maintains provenance for manuscript and delivery work.

## Principles and boundaries

The Skill plans, generates, checks, guides, and documents. Users own scientific decisions, licenses, local/HPC execution, and final conclusions. It never runs production scientific software, submits jobs, connects to remote systems, deletes user files without approval, or treats a static check or normal termination as proof of convergence or scientific truth. Planned parameters and actual parameters are separate; non-open software is reported truthfully, while open alternatives are reproduction suggestions only.

## Workflow and Quick Start

1. Clone and load the complete repository with root [`SKILL.md`](SKILL.md).
2. Provide a research goal, observations, structures, constraints, and required evidence.
3. Review and approve the Stage 1 plan.
4. Approve surface and then interface candidates where relevant.
5. Request the next dependency-safe input batch.
6. Review files and run them manually on your workstation/HPC.
7. Return actual inputs, outputs, logs, and structures for acceptance.
8. Request a numbered processing tutorial or evidence analysis.
9. Draft methods from actual records and archive the provenance chain.

See [Installation](docs/INSTALLATION_EN.md), [Usage and prompts](docs/USAGE_EN.md), and [Troubleshooting](docs/TROUBLESHOOTING_EN.md).

## Supported research workflow

The five stages are planning; surface design; interface design; formal-file generation; result processing/evidence analysis; manuscript and delivery. Capability, output, mapping, alternatives, and citation constraints are recorded in [`references/`](references/). Software support is version-sensitive and must be verified against the user's actual installation; no cross-program keyword mapping is assumed to be one-to-one.

## Examples, privacy, and contribution

A public, minimal prompt appears in [`examples/minimal_project_prompt.md`](examples/minimal_project_prompt.md). Do not share unpublished data, credentials, licensed assets, or real project outputs without authorization. See [Security](SECURITY.md), [Support](SUPPORT.md), and [Contributing](CONTRIBUTING.md).

## Repository layout

```text
SKILL.md  agents/  references/  scripts/  evals/  tests/
examples/  docs/  project_control/  assets/  .github/
```

The deterministic Python review scripts use the standard library only. They inspect records and generate review artifacts; they do not execute scientific calculations or remote commands.

## Citation and license

Please cite the software metadata in [`CITATION.cff`](CITATION.cff). Released 2026-07-19 as version 1.0.0 under the [MIT License](LICENSE).
