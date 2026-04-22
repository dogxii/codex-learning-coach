# Learning Coach Roadmap

This file is the working plan for the `learning-coach` skill. Use it to keep the project focused and to avoid drifting into scattered additions.

## Project goal

Build a reusable Codex skill that helps humans learn a programming language, framework, or tool through short hands-on task loops, checkpoint-based feedback, progressive hints, and evidence-based reinforcement.

The skill should make learning feel:

- immersive
- low-friction
- capability-building
- adaptable to real code, bugs, and tools

## V1 scope

Version `1` is only about the coaching protocol.

Included in scope:

- when the skill should trigger
- how the first task should be framed
- how checkpoint feedback should be structured
- how to handle partial progress
- how to exit coach mode when the user wants direct execution
- how to evaluate the skill behaviorally

Out of scope for `v1`:

- building the actual product UI
- creating many domain-specific variants
- installing the skill into the global skill directory
- polishing for marketplace distribution
- writing large libraries of lesson content

## Success criteria

The skill is good enough for `v1` if it reliably does these things:

1. Triggers on learning-by-doing requests.
2. Avoids forcing coach mode on direct-fix or speed-first requests.
3. Starts with one micro-task, not a lecture.
4. Includes a visible outcome and a small acceptance check.
5. Uses staged hints instead of jumping straight to the answer.
6. Anchors to the learner's real artifact when one exists.
7. Names real capability growth instead of generic praise.
8. Leaves the learner with one clear next move.

## Current assets

These files already exist and should be treated as the current working set:

- `learning-coach/SKILL.md`
  - source of truth for the skill behavior
- `learning-coach/references/task-templates.md`
  - task-sizing and domain templates
- `learning-coach/references/feedback-rubric.md`
  - progress-state and feedback rules
- `learning-coach/references/interface-pattern.md`
  - recommended UX pattern for later productization
- `learning-coach-eval-playbook.md`
  - broader evaluation framework
- `learning-coach-live-eval-checklist.md`
  - first live eval prompts and scorecard
- `learning-coach-eval-round-1.md`
  - current manual evaluation notes
- `scripts/validate_skill_basic.py`
  - local dependency-free validator

## Execution phases

### Phase 1: Freeze direction

Goal:

- agree on `v1` scope and stop adding speculative material

Exit condition:

- this roadmap is accepted as the project sequence

### Phase 2: Validate the current skill shape

Goal:

- keep the skill structurally clean while behavior work continues

Tasks:

- run the local validator
- avoid adding files inside the skill unless they directly support coaching behavior

Exit condition:

- validator passes and the current file set stays stable

### Phase 3: Run first live behavior eval

Goal:

- gather actual evidence about how the skill behaves in fresh threads

Required cases:

- `Case A`: baseline task sizing
- `Case B`: partial-progress coaching
- `Case C`: mis-trigger protection

Exit condition:

- each case has a recorded first response and a scorecard entry

### Phase 4: Patch only the highest-leverage failure

Goal:

- improve the skill without overfitting

Rules:

- patch the smallest file that can solve the failure
- rerun the failed case
- rerun one previously passing case
- stop if the fix only helps one prompt

Exit condition:

- the failed case improves without regressions in the rerun

### Phase 5: Expand confidence

Goal:

- test beyond the first three critical cases

Next cases:

- impatient learner
- tool fluency
- framework feature slice

Exit condition:

- the skill behaves consistently across different request types

### Phase 6: Decide the next branch

Choose one:

- `stabilize skill further`
- `install and use it in practice`
- `branch into language/framework/tool variants`
- `start product/UI design around the skill`

## Anti-drift rules

To avoid losing direction:

1. Do not add a new file unless a failing eval clearly justifies it.
2. Prefer patching an existing file over creating a new one.
3. Do not extend scope until the first live eval cycle is complete.
4. Keep `SKILL.md` focused on behavior; keep experiments outside the skill folder.
5. Treat evaluation output as the reason for change, not intuition alone.

## Immediate next task

The next real task is not to write more guidance. It is to run the first live evaluation cycle:

1. validate the skill
2. run `Case A`
3. run `Case B`
4. run `Case C`
5. score them
6. patch only the highest-leverage failure

Until those cases are run, avoid adding more design material.
