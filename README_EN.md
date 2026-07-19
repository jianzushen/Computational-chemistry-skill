<p align="center">
  <img src="assets/computational-chemistry-skill-preview.png" alt="Computational Chemistry Skill" width="100%">
</p>

<h1 align="center">Computational Chemistry Skill</h1>

<p align="center">
  An AI-assisted research workflow for computational chemistry and materials modeling
</p>

<p align="center">
  <a href="README.md">中文</a>
  ·
  <a href="README_EN.md"><strong>English</strong></a>
</p>

<p align="center">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-blue.svg">
  <img alt="Status" src="https://img.shields.io/badge/Status-In%20Development-orange.svg">
  <img alt="Domain" src="https://img.shields.io/badge/Domain-Computational%20Chemistry-2563EB.svg">
  <img alt="Workflow" src="https://img.shields.io/badge/Workflow-Human--in--the--Loop-475569.svg">
</p>

## Overview

Computational Chemistry Skill is a structured AI Skill for computational chemistry, quantum chemistry, materials modeling, and high-performance computing projects. It helps researchers translate scientific questions into calculation plans with clearly defined evidential roles and then supports model preparation, software input generation, HPC script preparation, result inspection, data-processing guidance, scientific interpretation, and manuscript method writing.

This project is not a quantum-chemistry or materials-simulation engine, and it does not run production calculations on behalf of the user. Its responsibility is to plan, generate, inspect, guide, and analyze. Users execute Quantum ESPRESSO, CP2K, Gaussian, ORCA, GROMACS, or other scientific software on their own workstation or HPC system and then return the actual input files, output files, and processed data to the workflow. The Skill evaluates whether the model is physically reasonable, whether the parameters are consistent, whether the calculation is valid, and whether the project can proceed to the next evidence node.

This human-in-the-loop design preserves researcher control over models, methods, and conclusions. It also prevents input-file generation, normal program termination, and scientific validity from being treated as equivalent conditions.

## Motivation

The main challenge in a computational chemistry project is usually not the syntax of a software input file. The more difficult question is determining which calculations are scientifically necessary and how different results should contribute to the final argument.

A single project may involve structural stability, adsorption tendency, charge transfer, electronic-state changes, interfacial bonding, and experimental response. These questions should not be addressed by indiscriminately adding calculations. Computational Chemistry Skill assigns a distinct role to each task. Binding energy evaluates thermodynamic favorability, charge-density difference identifies regions of electron accumulation and depletion, Bader analysis quantifies charge-transfer direction and magnitude, PDOS identifies the elemental and orbital origins of electronic-state changes, and COHP evaluates bonding and antibonding contributions between selected atom pairs.

Results are combined only when they provide complementary evidence. This reduces redundant calculations and prevents expensive tasks from being performed solely to repeat an existing conclusion.

The project also maintains traceability between models, actual input files, user-provided outputs, processed data, evidence nodes, and manuscript conclusions. Every major conclusion intended for publication should be traceable to a specific model version, actual calculation setup, and result file.

## Workflow

The workflow consists of a global control layer and five research stages. The global control layer records the current project stage, model version, parameter version, user approvals, result status, and next action. A user can leave the project and resume it later without restating every completed step.

The first stage defines the scientific questions and the calculation plan. The Skill reads the research objective, experimental observations, existing models, software constraints, and intended outputs. It then divides the overall goal into independent scientific questions. Each task must state which software and module will be used, which system will be calculated, which parameter will be obtained, which property the parameter represents, which calculation or experiment will provide corroborating evidence, and which conclusion the task is expected to support.

The user reviews the proposed plan before the workflow proceeds. Changes to tasks, controls, priorities, and methods are versioned, and the Skill analyzes how each modification affects the evidence chain and scientific scope.

The second stage prepares material models and calculation files. For surface models, the Skill can combine the user’s proposed structure with crystallographic and experimental information such as XRD preferred orientation, HRTEM lattice fringes, XPS surface states, EPR defect information, EXAFS coordination data, and FTIR or Raman surface-group evidence. It then defines the facet, termination, slab thickness, vacuum region, in-plane supercell, fixed layers, defects, dopants, functional groups, and magnetic state.

For material interfaces, the user selects two specific approved surfaces. The Skill evaluates two-dimensional lattice matching, relative rotation, strain distribution, lateral translation, interfacial distance, contact sites, periodic boundaries, and fixed regions. After the model is approved, the Skill generates geometry-optimization input files, local run scripts, or HPC submission scripts according to the software selected in the first stage.

The Skill never runs these files. The user performs the calculation and returns the actual input, output, error log, and final structure. The workflow then evaluates normal termination, electronic convergence, geometric convergence, and physical plausibility separately. A failed surface model returns to surface design, an invalid interface returns to interface design, and a numerically unstable but otherwise valid structure leads to regenerated parameters or restart files.

Formal calculations are generated in dependency-aware batches. A validated high-accuracy static calculation may be followed by binding-energy references, charge-density calculations, DOS or PDOS tasks, or bonding analyses. A later batch is generated only after the result from the preceding batch has been returned and accepted. This prevents structural or methodological errors from propagating into all downstream calculations.

The third stage guides data processing and performs targeted interpretation. Plot generation is not a required part of this stage. Users may upload raw outputs, partially processed files, CSV or spreadsheet tables, integrated values, peak positions, charge data, or electronic-structure data.

When a user does not know how to process a result, the Skill first provides a numbered workflow covering result validation, parameter verification, data extraction, unit and reference alignment, required integration or calculation, comparability checks, and preparation of a standard upload table. A user can then ask about a specific step or state that they have already reached a given point in the workflow.

After processed data are uploaded, the Skill checks completeness, comparability, reference definitions, and model versions before interpreting trends. It determines what the data directly show, what physical meaning can be assigned, which evidence node is supported, which conclusions remain outside the scope of the data, and whether different results are mutually consistent.

The fourth stage generates scientific conclusions and manuscript-ready computational descriptions. The method section is written from the actual input and output records rather than from the original planning parameters. The Skill distinguishes planned parameters from the settings actually used by the researcher and records differences that may affect reproducibility or interpretation.

When a calculation was performed with non-open-source software, the actual software name, version, and module remain part of the calculation record. The Skill may additionally prepare an open-source reproduction pathway using Quantum ESPRESSO, CP2K, ORCA, Psi4, NWChem, GROMACS, or another appropriate tool. This alternative is presented as a future reproduction or migration suggestion and is not described as the source of the existing results.

The fifth stage organizes the project for delivery and archiving. It assembles the approved plans, model files, calculation inputs, HPC scripts, user results, processed data, analysis records, manuscript text, and open-source reproduction notes. It also creates a file manifest, reproducibility record, missing-item report, and delivery checklist. Temporary or duplicate files are identified for review but are not deleted without explicit user approval.

## Usage

After installing the Skill, a project can begin directly from a scientific question:

    Design a computational chemistry plan for my experimental observations and explain the evidential role of each calculation.

A user who already has a material structure can provide the file and current objective:

    I have a CIF file and HRTEM facet information. Help me design an appropriate surface model.

Once an interface has been defined, the Skill can generate software-specific files:

    Using the Quantum ESPRESSO method approved in Stage 1, generate geometry-optimization inputs and a SLURM script for the current interface.

The user then runs the calculation independently and returns the actual results:

    Here are the geometry-optimization input, output, error log, and final structure. Check whether the model can proceed to formal calculations.

Data processing can begin from any point:

    The PDOS calculation is complete, but I do not know how to process the output. Give me the complete workflow.

Processed results can also be uploaded directly:

    Here is a table containing binding energies, Bader charges, and PDOS descriptors. Determine which conclusions are supported and whether the results corroborate one another.

After the evidence chain is complete, the Skill can prepare manuscript content:

    Write the computational methods and results discussion using the actual calculation files and the approved scientific conclusions.

## Responsibilities

The Skill is responsible for translating research questions into calculation tasks, checking model logic, generating inputs and run scripts, guiding data processing, evaluating returned results, and converting validated evidence into scientific conclusions and manuscript text.

The user is responsible for approving research objectives and model choices, reviewing generated files, running calculations in a properly licensed software environment, preserving actual input and output files, and taking responsibility for the final published work.

Passing static validation means that no obvious structural, formatting, or parameter-logic issue was detected. It does not guarantee convergence. Normal program termination does not by itself establish that the model or scientific interpretation is valid.

## Intended Research Scenarios

The Skill is intended for periodic materials, surfaces, heterogeneous interfaces, two-dimensional materials, metal-organic frameworks, polymer–inorganic composites, defect and dopant models, molecular adsorption, and finite molecular or cluster systems.

The software route depends on periodicity, system size, electronic structure, and target properties. Full periodic interfaces are generally suited to Quantum ESPRESSO or CP2K. Finite molecules and clusters may use Gaussian, ORCA, Psi4, or NWChem. Classical conformational sampling and molecular dynamics may use GROMACS, LAMMPS, or OpenMM. ASE, pymatgen, and spglib can support model construction, while Multiwfn, Bader tools, Critic2, and LOBSTER can support selected analysis workflows.

The fact that a program can technically perform a calculation does not automatically make it appropriate for the scientific question. Software–model compatibility is checked before files are generated.

## Repository Structure

The planned repository structure is:

    computational-chemistry-skill/
    ├── SKILL.md
    ├── README.md
    ├── README_EN.md
    ├── LICENSE
    ├── CODE_OF_CONDUCT.md
    ├── CONTRIBUTING.md
    ├── SECURITY.md
    ├── agents/
    ├── references/
    ├── scripts/
    ├── assets/
    ├── evals/
    └── project_control/

`SKILL.md` defines the primary control logic. `references/` stores stage prompts and software rules. `scripts/` contains deterministic model-processing, input-generation, static-validation, and archiving tools. `assets/` stores interface resources. `evals/` contains test cases. `project_control/` stores workflow states, approvals, and provenance records.

## Project Status

The project is currently under design and development. The repository interface, README files, code of conduct, contribution guide, security policy, and governance files are being prepared before the main Skill files, stage prompts, software capability matrices, deterministic scripts, and evaluation cases are uploaded.

The directory structure, prompt interfaces, and file formats may change before the first stable release.

## Reproducibility and Licensing

This repository is released under the MIT License, but that license applies only to code and documentation authored within this project. User research files, commercial software, third-party pseudopotentials, basis sets, force fields, databases, and external tools remain subject to their original licenses.

The Skill does not automatically package or publish restricted license files, commercial databases, credentials, or private research data. Before public release, users should check for HPC account names, private paths, license-server information, unpublished structures, and other sensitive content.

## Contributing

Contributions involving bug fixes, input templates, scheduler scripts, data-processing tutorials, static-validation rules, and evaluation cases are welcome. Changes to the core workflow, evidence logic, stage dependencies, or security boundaries should first be discussed through an Issue.

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## Security

Do not disclose unresolved command-execution, file-overwrite, path-traversal, credential-exposure, or HTML-injection vulnerabilities in a public Issue. Follow [SECURITY.md](SECURITY.md) for private reporting instructions.

## Code of Conduct

Participation in this project requires compliance with [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License

This project is licensed under the [MIT License](LICENSE).
