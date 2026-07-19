# Usage

Start a new project with the research goal, observations, available structure files (CIF, XYZ, POSCAR, or an explicit statement that none are available), software constraints, and the evidence required. The Skill will identify missing information, make a Stage 1 plan, and wait for approval.

Copy and adapt these prompts; replace brackets with real, shareable information.

1. **Experimental observation:** “From these observations [summary], create a Stage 1 evidence plan. State what each task can and cannot support; do not run calculations.”
2. **CIF to surface:** “I provide [relative CIF path] and facet evidence [summary]. Propose surface candidates for approval.”
3. **Interface:** “Use approved surfaces [IDs] to propose lattice matches and interface candidates; wait for approval.”
4. **Input generation:** “For approved model [ID] and actual available Quantum ESPRESSO or CP2K version [version], prepare the next dependency-safe input batch and static-review checklist. I will run it manually.”
5. **Optimization acceptance:** “I upload actual input, output, error log, and final structure. Check completion, electronic and ionic convergence, and physical plausibility separately.”
6. **Processing tutorial:** “Give a numbered tutorial for PDOS, Bader, CDD, or COHP. Continue from step [N].”
7. **Evidence:** “I upload processed data and reference definitions. Check comparability and state supported and unsupported conclusions.”
8. **Manuscript:** “Draft computational methods/results from these actual input and output records; distinguish planned from actual parameters.”
9. **Resume:** “Resume project [ID] from this state file and these changed records [relative paths].”
10. **Archive:** “Prepare an archive inventory and proposed cleanup list; do not delete anything.”

Users manually review generated files, execute local/HPC jobs, and return actual inputs, outputs, logs, structures, and processed data. Do not upload unpublished data, credentials, commercial program files, or restricted assets without authorization.
