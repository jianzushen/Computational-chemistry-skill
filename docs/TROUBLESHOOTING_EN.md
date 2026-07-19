# Troubleshooting

| Symptom | Check and remedy | Return stage? |
|---|---|---|
| Skill not recognized | Confirm root `SKILL.md`, its front matter, and the platform's custom-Skill loading rule; reload the complete directory. | No |
| `openai.yaml` fails | Validate YAML indentation and retain only the existing minimal `interface` fields. | No |
| Missing reference/link | Keep relative directories together; run the repository link check before loading. | No |
| Structure cannot be read | Provide a permitted CIF/XYZ/POSCAR, units, cell/charge/spin metadata, and a relative filename. | Stage 1 or 2.1 |
| Unsupported software/version | Compare against the capability matrix; obtain user approval for another documented route. | Stage 1 |
| Input/output incomplete | Return actual input, main output, final structure, scheduler stderr/error log, and dependencies required by the output contract. | 2.3 |
| Program ended but did not converge | Inspect electronic and geometry criteria separately; normal termination is not acceptance. | 2.3 |
| Parameters or references differ | Record planned versus actual settings; align energy/charge signs, units, cells, grids, and reference systems. | 2.3 or 3 |
| State cannot resume | Supply the state template, approvals, model/parameter versions, and changed relative paths. | Relevant stage |
| README image missing | Confirm `assets/computational-chemistry-skill-preview.png` exists with exact case. | No |
| Sensitive/private content appears | Remove or redact it before sharing; never add credentials, absolute private paths, or unpublished data. | No |
