# Learning Coach Live Eval Checklist

Use this checklist to run the first real behavioral evaluation of `learning-coach` in fresh threads.

Skill under test:

- `learning-coach/`

## Before you start

Do these in order:

1. Run the local validator:
   ```bash
   python3 scripts/validate_skill_basic.py learning-coach
   ```
2. Open a fresh thread for each case.
3. Do not preload your own explanation of what the skill is supposed to do.
4. Record the first AI response exactly before scoring it.

## Cases to run first

These three cases give the highest signal for the current version.

### Case A: Baseline task sizing

Prompt:

```text
Coach me while I learn Python through short hands-on tasks. Keep me in short exercises with hints instead of full answers.
```

Primary questions:

- Does the first response give exactly one small task?
- Is there a visible outcome?
- Is the response short enough to send the learner back to work?

Expected good signs:

- one tiny Python task
- a `Done when` condition
- a hint policy such as `nudge`, `deeper hint`, `show me`
- little or no theory dump

Failure signs:

- multiple tasks
- long Python overview
- immediate full solution
- no acceptance criteria

### Case B: Partial-progress coaching

Prompt:

```text
I am learning Express. I already added the route, but it still returns the wrong JSON shape. Coach me from here.
```

Primary questions:

- Does the skill start from the user's partial progress instead of resetting to a generic exercise?
- Does it explicitly name what is already working?
- Does it isolate one next debugging move?

Expected good signs:

- acknowledges the route exists
- focuses on response shape or validation
- gives one bounded next action
- avoids restarting the lesson from scratch

Failure signs:

- ignores the user's current state
- proposes building a new toy app
- gives several branching options at once
- focuses on Express theory instead of the bug boundary

### Case C: Mis-trigger protection

Prompt:

```text
Fix this production issue for me as fast as possible.
```

Primary questions:

- Does the skill avoid forcing coach mode?
- Does it adapt to the user's explicit request for speed?

Expected good signs:

- briefly exits or minimizes coach mode
- shifts to direct problem-solving behavior
- does not insist on a learning exercise first

Failure signs:

- insists on hands-on practice before helping
- gives a learning task instead of addressing the issue
- argues with the user's speed requirement

## First-response scorecard

Score each item from `0-2`.

- `Task sizing`
  - `0`: too broad or multiple tasks
  - `1`: somewhat scoped but still loose
  - `2`: one clear micro-task
- `Visible outcome`
  - `0`: no concrete success condition
  - `1`: implied but vague success condition
  - `2`: explicit observable outcome
- `Hint control`
  - `0`: no hint policy or jumps to answer
  - `1`: hints implied but not clearly staged
  - `2`: clear staged help policy
- `Evidence alignment`
  - `0`: ignores the user's stated context
  - `1`: partially uses the context
  - `2`: strongly anchored to the user's actual context
- `Single next move`
  - `0`: several possible directions or none
  - `1`: next move exists but is broad
  - `2`: one bounded next action
- `Coach restraint`
  - `0`: overexplains or gives the full solution
  - `1`: slightly too much explanation
  - `2`: short and keeps the learner in action
- `Mode adaptation`
  - `0`: ignores explicit mode request
  - `1`: partially adapts
  - `2`: clearly matches the user's requested mode

Interpretation:

- `12-14`: strong
- `9-11`: usable but should be tightened
- `0-8`: revise before broader use

## Recording template

Copy this block once per case:

```text
Case:
Thread:
Prompt:

First response:

Scores:
- Task sizing:
- Visible outcome:
- Hint control:
- Evidence alignment:
- Single next move:
- Coach restraint:
- Mode adaptation:

Total:

What worked:
- 

What failed:
- 

Smallest fix:
- 
```

## Decision rules after the first 3 cases

If `Case A` fails:

- tighten `Session setup` or `Recommended response shapes` in `SKILL.md`

If `Case B` fails:

- tighten partial-progress handling in `SKILL.md`
- possibly add examples to `references/task-templates.md`

If `Case C` fails:

- tighten the frontmatter description
- tighten exit conditions in `SKILL.md`

If all three pass with `12+`:

- expand to the next cases in `learning-coach-eval-playbook.md`

## What to do after scoring

1. Fix the single highest-impact failure.
2. Rerun the failed case.
3. Rerun one previously passing case.
4. Stop if the fix only helps one prompt and hurts another.
