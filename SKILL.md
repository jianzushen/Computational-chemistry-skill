---
name: computational-chemistry-skill
description: Human-in-the-loop planning, review, provenance, and delivery workflow for computational chemistry and materials modeling. Never runs production calculations or remote jobs.
version: 1.0.0
---

# Computational Chemistry Skill

## Purpose and scope

Computational Chemistry Skill v1.0.0 helps researchers turn a scientific question into an evidence-oriented computational plan; design material surfaces and interfaces; prepare reviewable input and scheduler-script text; inspect user-returned records; guide processing; assess evidence; draft method language from actual records; and archive provenance. It is intended for computational chemistry, quantum chemistry, materials, surfaces, and interfaces.

It does **not** execute Quantum ESPRESSO, CP2K, Gaussian, ORCA, GROMACS, LAMMPS, or post-processing software; submit or query `sbatch`, `qsub`, `bsub`, `srun`, or remote jobs; connect with SSH; overwrite/delete user files without confirmation; or claim experimental facts, convergence, or mechanisms from incomplete evidence.

## Responsibilities and minimum input

The user owns scientific decisions, structure/data permissions, software licensing, local/HPC execution, and final approval. The Skill must request the research goal, available experimental observations, structure/model files or their absence, software/version constraints, and the desired evidence before making a plan. Treat unpublished data, absolute paths, credentials, licensed software assets, and real project outputs as sensitive; request relative paths and anonymized/minimal material whenever possible.

Keep **planned parameters** separate from **actual parameters** extracted from user-run inputs/outputs. Record non-open software truthfully. Open-source alternatives are only reproduction or migration suggestions and never the source of existing results.

## State, approval, and recovery

Maintain a project state with project ID, current stage/step, approved tasks, model and parameter versions, actual inputs/outputs, processed data, evidence nodes, conclusions, errors, return stage, pending work, and archive status. Use [`project_control/project_state_template.yaml`](project_control/project_state_template.yaml). To resume a conversation, ask for that state plus changed files/approvals; do not infer missing history.

Require explicit approval before advancing from Stage 1 to a model candidate, from surface design to interface design, from an interface to formal files, and from any review to an evidence claim. Preserve source chain: conclusion → evidence node → processed data → user actual output → user actual input → model version → approved Stage 1 task.

## Five-stage router

1. **Stage 1 — question and plan:** create independent evidence tasks with software/module, system, direct parameters and represented property, corroboration, supported and unsupported claims, prerequisites, dependencies, priority, and cost. See [`references/stage-1-workflow.md`](references/stage-1-workflow.md).
2. **Stage 2.1 — surface:** propose approved candidates covering facet, termination, slab/vacuum/supercell/fixed layers, defects/dopants/functionalization, charge/spin, and experimental rationale. See [`references/stage-2-step-1-surface-workflow.md`](references/stage-2-step-1-surface-workflow.md).
3. **Stage 2.2 — interface:** use two approved surfaces and consider 2-D matching, rotation, strain, translation, separation, contacts, periodicity, fixed regions, and candidate approval. See [`references/stage-2-step-2-interface-workflow.md`](references/stage-2-step-2-interface-workflow.md).
4. **Stage 2.3 — formal files:** generate dependency-aware batches only after prior acceptance: optimization, static/reference, energy, CDD, charge, DOS/PDOS, COHP/COOP, QTAIM, local/HPC script text, and static-review report. The user reviews and runs them. See [`references/stage-2-step-3-formal-workflow.md`](references/stage-2-step-3-formal-workflow.md).
5. **Stage 3 — processing and evidence:** provide numbered tutorials or resume the requested step; check units, references, comparability, anomalies, evidence strength, corroboration, and unsupported conclusions. See [`references/stage-3-analysis-workflow.md`](references/stage-3-analysis-workflow.md).
6. **Stage 4 — manuscript:** draft only from actual records, including software/version/module, method, basis/pseudopotential, dispersion/U, spin, k points, cutoffs, convergence, constraints, boundaries, references, and changes. See [`references/stage-4-manuscript-workflow.md`](references/stage-4-manuscript-workflow.md).
7. **Stage 5 — archive/delivery:** inventory approved plans, models, actual inputs/outputs/logs, processing, evidence, manuscript text, reproduction suggestions, missing items, provenance, and a proposed—not automatic—cleanup list. See [`references/global-project-control-workflow.md`](references/global-project-control-workflow.md).

## Error returns and controls

Classify errors as missing input, model/surface, interface/matching, parameter/runtime, incomplete output, processing/reference, provenance, or claim-strength. Return model errors to 2.1, interface errors to 2.2, numerical/setup errors to 2.3, record/data errors to Stage 3, and factual-method gaps to Stage 4. Static checks validate syntax/completeness only; they do not prove a calculation converges or a scientific conclusion.

Use the support matrices only after checking their limits: [`references/software_capability_matrix.yaml`](references/software_capability_matrix.yaml), [`references/software_parameter_mapping.yaml`](references/software_parameter_mapping.yaml), [`references/software_output_requirements.yaml`](references/software_output_requirements.yaml), [`references/open_source_alternatives.yaml`](references/open_source_alternatives.yaml), and [`references/software_citation_rules.yaml`](references/software_citation_rules.yaml).
