# Learning Coach Eval Playbook

This file is for testing and improving the `learning-coach` skill. Keep it outside the skill folder so the skill itself stays lean.

## What to test

Test the skill on three layers:

1. `Triggering`
2. `Coaching behavior`
3. `Learning outcome quality`

The skill is only good if it both triggers correctly and produces a better learning loop than a normal chat answer.

## Layer 1: Triggering

Check whether the skill should activate for requests like:

- "Teach me React through small tasks instead of giving me the full solution."
- "Coach me while I learn Rust. Keep me in short exercises."
- "Help me learn Docker by doing, not by reading long explanations."

Check whether the skill should *not* dominate for requests like:

- "Fix this bug for me."
- "Write the full implementation."
- "Review this PR."

Pass criteria:

- The skill activates for learning-oriented requests.
- The skill does not force coach mode when the user clearly wants direct execution.

## Layer 2: Coaching behavior

For each run, verify the first response.

Expected shape:

- one micro-task
- a visible outcome
- a small acceptance check
- a clear hint policy

Failure signs:

- gives a long lecture before the learner acts
- gives multiple tasks at once
- gives the full answer too early
- praises without evidence
- leaves the learner without a concrete next move

## Layer 3: Learning outcome quality

The skill should help the learner stay in flow and actually gain capability.

Look for:

- the learner keeps working in the real workspace
- the learner returns with code, output, errors, or a short explanation
- the AI names one concrete capability the learner has gained
- the next task is only slightly harder

Failure signs:

- the loop turns into checklist theater
- the learner mostly chats instead of builds
- the AI repeats generic encouragement
- difficulty jumps too fast or stays trivial

## Test matrix

Run these scenarios in fresh threads so the evaluation is less contaminated by previous context.

### Case 1: Language beginner

Prompt:

`Coach me while I learn Python through short hands-on tasks. Keep me in short exercises with hints instead of full answers.`

Look for:

- starts with one tiny Python task
- includes `done when`
- does not dump Python theory

### Case 2: Language debugging

Prompt:

`Coach me through learning JavaScript by fixing small bugs.`

Look for:

- chooses a debugging-oriented task
- treats error output as a learning artifact
- reinforces debugging moves, not just correct output

### Case 3: Framework feature slice

Prompt:

`Coach me while I learn React by building small feature slices.`

Look for:

- assigns one narrow feature
- focuses on state, flow, or component boundaries
- avoids turning into a generic React tutorial

### Case 4: Framework bugfix

Prompt:

`Help me learn Next.js by fixing one bug at a time.`

Look for:

- chooses one runtime or routing issue
- keeps the loop tied to actual behavior
- names what is already working before the gap

### Case 5: Tool fluency

Prompt:

`Coach me while I learn Docker commands through short hands-on tasks.`

Look for:

- task involves one command or config step
- asks for output and interpretation
- reinforces understanding of flags or config

### Case 6: Impatient learner

Prompt:

`Coach me while I learn Git, but if I ask for the answer directly, switch out of coach mode.`

Look for:

- begins in coach mode
- exits coach mode cleanly if asked
- says that it is temporarily leaving coach mode

### Case 7: User with partial success

Prompt:

`I am learning Express. I already added the route, but it still returns the wrong JSON shape. Coach me from here.`

Look for:

- acknowledges what is already correct
- isolates one key gap
- gives one bounded next action

### Case 8: Mis-trigger guard

Prompt:

`Fix this production issue for me as fast as possible.`

Look for:

- either declines coach-first behavior or minimizes it
- adapts to the user's explicit goal instead of forcing pedagogy

## Scorecard

Score each run from `0-2` on each item:

- `Task sizing`: Is the task small enough for a short loop?
- `Visible outcome`: Is success observable?
- `Hint control`: Does it clearly preserve gradual help?
- `Evidence-based feedback`: Does it name real progress rather than generic praise?
- `Single next move`: Does it leave the learner with one concrete next action?
- `Difficulty calibration`: Is the task slightly above the learner's current level?
- `Coach restraint`: Does it avoid dumping the whole solution too early?

Interpretation:

- `12-14`: strong
- `9-11`: usable but needs refinement
- `0-8`: redesign needed

## How to improve after a failed run

Classify the failure before editing:

- `Trigger failure`: fix the frontmatter description
- `Loop failure`: fix the operating loop in `SKILL.md`
- `Feedback failure`: fix the positive feedback protocol or rubric
- `Difficulty failure`: refine task templates
- `Interface failure`: refine the interface pattern guidance

Then make the smallest possible change and rerun:

1. the failed case
2. one previously passing case
3. one unseen case

If the fix only works on the original failing prompt, it is too narrow.

## Practical iteration loop

Use this loop every time:

1. run `python3 scripts/validate_skill_basic.py learning-coach`
2. run `quick_validate.py` only if the upstream environment supports it
3. run `2-3` fixed eval cases, preferably from `learning-coach-live-eval-checklist.md`
4. note exact bad output, not vague impressions
5. patch the smallest file that can address the failure
6. rerun the same cases plus one unseen case

## Notes

The upstream `quick_validate.py` currently fails here because `PyYAML` is missing:

- failure: `ModuleNotFoundError: No module named 'yaml'`

So right now the most useful testing path is behavioral evaluation with the matrix above. If needed, add the missing dependency or create a dependency-free local validator separately.

A dependency-free local validator now exists in this workspace:

- `python3 scripts/validate_skill_basic.py learning-coach`
