# Stage 1 Review, Modification, Impact, and Approval

## Contents

1. Completion rule
2. Initial artifact generation
3. Browser review
4. State machine
5. Edit submission and validation
6. Change and impact analysis
7. User decisions
8. Final approval
9. Failure handling

## Completion rule

Do not end stage 1 after presenting the scientific plan. Require all of the following:

- create a structured initial plan;
- generate the browser review page;
- let the user inspect and edit the plan;
- create an immutable version for each submitted edit;
- compare the two most recent candidate versions;
- recalculate scientific and workload weights;
- reassess evidence integrity and expected-result effects;
- obtain explicit final user confirmation;
- generate the approved baseline files;
- set status to `APPROVED`.

Never enter stage 2 automatically.

## Initial artifact generation

After writing and validating a source plan JSON that follows `stage-1-plan-schema.md`, run:

```text
python <skill>/scripts/stage1_review.py init --plan <source-plan.json> --planning-dir <project>/planning
```

Generate and retain:

```text
planning/
├── stage1_plan_v001.json
├── stage1_plan_v001.md
├── stage1_review.html
├── stage1_review.css
├── stage1_review.js
├── stage1_status.json
├── stage1_change_log.json
└── stage1_impact_analysis.md
```

Never overwrite `stage1_plan_v001.json`. Generate `v002`, `v003`, and later versions sequentially for edits and restorations. Keep JSON as the formal data source, Markdown as a readable rendering, and HTML as the interaction surface.

## Browser review

Start the local service:

```text
python <skill>/scripts/stage1_review.py serve --planning-dir <project>/planning --open
```

Prefer the current system or in-app browser. If automatic opening fails, keep the local service running and give the user the printed `http://127.0.0.1:<port>/` address. Browser failure must not remove or bypass plan data and user review.

Ensure the page exposes these views:

- 当前方案
- 方案编辑
- 版本历史
- 前后差异
- 科学权重变化
- 工作量变化
- 证据链变化
- 结果影响
- 风险提示

The plan editor defaults to the structured form. Keep the complete JSON as the only formal in-memory and persisted plan representation, but do not require ordinary users to edit it directly. The form and the advanced JSON editor must synchronize through one plan object, preserve unknown extension fields and stable IDs, and reject invalid JSON or Schema-invalid changes before they can replace the last valid object.

Keep project, stage, version, status, hash, timestamps, internal IDs, and raw `manual_overrides` read-only in the ordinary form. Protected-value changes must use the dedicated dialog, collect a reason, and generate the existing `manual_overrides` record automatically. Saving `stage1_plan_draft.json` is a non-versioned draft action: it must not change the stage status, create a numbered version, or authorize approval.

The page may add non-breaking editor endpoints for draft saving, validation, and starting the existing final browser gate. Formal edits must still use the existing immutable-version submission logic, and final approval must still use the hash-bound `stage1_review.py review` flow with matching `request_id`, `stage`, and `content_hash`.

Display every task field required by `stage-1-plan-schema.md`. Do not display estimated runtime, memory, storage, or other unsupported hardware estimates.

## State machine

Use only these stage-1 states:

```text
WAITING_FOR_USER_APPROVAL
  └─ submit edit → USER_EDITED_PENDING_ANALYSIS
       └─ analysis complete → IMPACT_ANALYSIS_READY
            ├─ accept → WAITING_FOR_FINAL_APPROVAL
            ├─ continue → WAITING_FOR_USER_APPROVAL
            ├─ restore → new version → IMPACT_ANALYSIS_READY
            └─ reject → previous valid candidate → WAITING_FOR_FINAL_APPROVAL
                 └─ explicit final confirmation → APPROVED
```

Keep `stage2_access` false in every state except `APPROVED`.

If status is `WAITING_FOR_USER_APPROVAL`, `USER_EDITED_PENDING_ANALYSIS`, `IMPACT_ANALYSIS_READY`, or `WAITING_FOR_FINAL_APPROVAL`, do not generate formal inputs, submit jobs, run computations, extract results, or perform post-processing.

## Edit submission and validation

Allow the user to change goals, subquestions, systems, controls, software, modules, methods, target parameters, data forms, priorities, prerequisites, order, necessity, alternatives, evidence relationships, and notes. Allow additions, deletions, replacements, merges, splits, and order changes.

Require a modification reason. On submission:

1. set `USER_EDITED_PENDING_ANALYSIS`;
2. create the next immutable version with time, source, reason, and before/after states;
3. run format, logic, dependency, control, redundancy, evidence-integrity, and relative-workload checks;
4. generate a version-specific impact report and update `stage1_impact_analysis.md` as the latest report;
5. set `IMPACT_ANALYSIS_READY`.

Do not silently change protected values. Protect the project identifier, historical versions, original files, historical change records, detected software versions, existing computation outputs, experimental source data, and checksums. Require a recorded manual-override path and reason for permitted metadata corrections. Never rewrite original data through this workflow.

Warn clearly about deleting core tasks, removing necessary controls, changing a key method, changing the main research object, or changing the core scientific goal. Do not block a scientifically risky choice merely because it is risky; do block final approval while structural validation errors remain.

## Change and impact analysis

Compare the previous candidate with the new version. Identify additions, deletions, replacements, merges, splits, order changes, software/module/method changes, target-parameter changes, control changes, evidence-role changes, priority changes, and weight changes.

For every change, retain:

- old and new values;
- user reason;
- impact level and concrete reason;
- scientific-weight and workload-weight effects;
- evidence-chain effect;
- expected-result effect;
- recommended handling.

Use impact levels:

- `LOW`: expression, route, or non-core detail changes without changing core data or conclusions;
- `MEDIUM`: precision, comparability, workload, or partial mechanism depth changes while the goal remains answerable;
- `HIGH`: key-method change, important evidence deletion, necessary-control removal, or material weakening of the conclusion;
- `CRITICAL`: broken evidence chain, unavailable key observable, lost comparability, invalid dependency graph, or inability to answer the original question.

Explain the label; never emit an unexplained risk tag.

Recalculate scientific and workload weights separately. Preserve the component rationales. Use the execution priority index only for ordering assistance. Retain high-scientific-weight necessary tasks even when expensive, and scrutinize low-scientific/high-workload tasks for redundancy.

Compare workload using task count, model count, control count, configuration screening, parameter tests, method complexity, workflow steps, and post-processing difficulty. Use relative labels or weight changes. Never convert them to runtime, memory, or storage estimates.

Distinguish “the conclusion remains supported but mechanism depth decreases” from “the conclusion loses direct support.” Apply specific reasoning where relevant:

- spatial charge map removed but quantitative population retained: amount/direction remain, spatial evidence is lost;
- quantitative population removed but spatial map retained: accumulation/depletion remain, reliable transferred amount is lost;
- PDOS removed but DOS retained: global changes remain, atomic/orbital attribution weakens;
- COHP removed: stability may remain supported, atom-pair bonding/antibonding interpretation weakens;
- core energy removed: the associated thermodynamic conclusion loses direct evidence;
- necessary control removed: difference quantities or comparisons may become invalid;
- task added: state its new independent evidence and justify its extra workload;
- software or theory changed: assess implementation, defaults, precision, compatibility, post-processing, and comparability.

## User decisions

After impact analysis, do not accept automatically. Offer:

- 接受修改并更新方案
- 继续修改
- 恢复上一版本
- 拒绝当前修改

On continue, retain the submitted version as a draft and reopen editing. On restore, create a new restoration version; never delete the version being restored from or the intervening history. On reject, retain the rejected version and change log while returning the prior valid plan as the current candidate.

On accept, set `WAITING_FOR_FINAL_APPROVAL`. Acceptance of a modification is not final approval and does not authorize stage 2.

## Final approval

While status is `WAITING_FOR_FINAL_APPROVAL`, run the hash-bound `stage1_review.py review` gate. It temporarily sets `WAITING_FOR_REVIEW_DECISION`; only a matching confirmed `approved` decision may generate exactly these baseline files without overwriting an existing baseline:

```text
stage1_plan_approved.json
stage1_plan_approved.md
stage1_approval_record.json
```

Record final version, confirmation time and actor, core goal, retained core tasks, deleted or replaced tasks, major scientific and workload weights, key risks, evidence-chain integrity, validation warnings, approval status, and approved-plan checksum.

Set status to `APPROVED` and `stage2_access` to true only after all three files are successfully written. Even then, stop and wait for an explicit stage-2 request.

## Failure handling

- Preserve JSON versions if the browser cannot open; retry or provide the local address.
- Preserve a submitted version even when validation finds problems; report the problems and prevent final approval until structural errors are resolved.
- Do not overwrite an existing approved baseline. Require a separately authorized revision workflow.
- If software/module/data compatibility is impossible, explain the technical issue and propose an executable alternative.
- If an edit rejects the research hypothesis or breaks the minimal evidence chain, stop expensive downstream planning and ask the user whether to revise the model, question, or method.
