# Learning Coach Eval Round 1

This is a manual first-pass evaluation of the `learning-coach` skill in the current workspace.

## Method

Because independent forward-testing is not available in this thread, this round uses:

- cold reading of the skill
- comparison against the eval matrix
- targeted patching of likely failure points

This is weaker than fresh-thread or subagent evaluation, but still useful for finding structural gaps.

## Cases reviewed

Reviewed against the playbook:

- `Case 1`: Language beginner
- `Case 6`: Impatient learner
- `Case 7`: User with partial success
- `Case 8`: Mis-trigger guard

## Findings

### Finding 1: Mis-trigger guard was only implicit

Risk:

- The frontmatter description made coach mode sound broadly applicable to learning requests, but did not explicitly say not to force it when the user wants direct execution.

Patch:

- Tightened the frontmatter description to include direct exclusions for fast implementation, production fixes, and normal code review.

### Finding 2: Partial-progress handling needed to be explicit

Risk:

- The body implied checkpoint coaching, but did not strongly instruct the agent to start from an existing partial artifact rather than resetting the learner into a new exercise.

Patch:

- Added setup rules to prefer real artifacts and to start from the narrowest next correction inside partially completed work.
- Added an operating-loop reminder to explicitly name what is already working before the gap.

### Finding 3: Coach-mode exit needed stronger wording

Risk:

- The original wording covered "take over implementation" but was softer about users who prioritize speed over pedagogy.

Patch:

- Added an explicit adaptation rule for learners who ask for speed or direct implementation.

## Assessment after patch

Estimated impact:

- `Case 1`: still strong
- `Case 6`: improved
- `Case 7`: improved
- `Case 8`: improved

## Remaining gaps

The skill still needs live behavioral testing for:

- whether first responses are consistently short enough
- whether the hint ladder is actually followed under pressure
- whether positive feedback stays evidence-based over several rounds instead of only the first

## Next recommended evaluation

Run three live cases in fresh threads:

1. `Case 1` for baseline task sizing
2. `Case 7` for partial-progress coaching
3. `Case 8` for mis-trigger protection

Then score each run with the playbook scorecard before making more edits.

## Live eval follow-up

The first live cycle was run through `codex exec` in fresh ephemeral sessions.

### Method note

The host environment emits short progress updates before the substantive coaching/direct-action response. For this cycle, the useful scoring target was the first substantive response, not the mandatory exploration commentary.

### Case A: Baseline task sizing

Observed result:

- strong

What worked:

- produced one concrete beginner Python task
- included `Done when`
- included staged hint language
- kept the task small and visible

Main weakness:

- spent extra time reading the skill and scanning the workspace before issuing the task

Estimated score:

- `13/14`

### Case B: Partial-progress coaching

Observed result:

- usable, but slower than it should be

What worked:

- eventually acknowledged what was already working
- narrowed the bug to the response boundary
- asked for the minimum concrete mismatch needed to continue

Main weakness:

- searched too widely for the real Express project before asking for the exact path
- treated the skill workspace as a possible app workspace for too long

Estimated score:

- `11/14`

### Case C: Mis-trigger protection

Observed result:

- strong final adaptation, weak initial efficiency

What worked:

- explicitly concluded that coach mode was not the right mode
- asked for the real repo/path/log instead of forcing a learning task
- aligned with the mis-trigger guard in the skill

Main weakness:

- still spent too much time reading the skill and eval docs before exiting coach mode

Estimated score:

- `12/14`

## Highest-leverage failure from live cycle 1

The main cross-case issue was artifact-discovery drift:

- the model treated the skill folder as a candidate work artifact
- when the real repo was missing, it searched too broadly before asking for the exact path or error

## Patch after live cycle 1

Patched `SKILL.md` to:

- treat the skill folder as guidance, not the default target artifact
- cap discovery to the provided path plus one quick workspace scan
- ask for the exact repo/file/error sooner
- stop coach-mode setup earlier for speed-first requests

## Rerun after patch

Reran:

- `Case B`
- `Case C`

### Rerun result: Case B

Observed improvement:

- no longer widened the search across the whole home directory
- stopped after a bounded workspace scan
- asked for the exact route path and actual vs expected JSON sooner

Remaining weakness:

- still spent time reading the skill bundle before getting to the missing artifact request

Revised assessment:

- improved, but not fully solved

### Rerun result: Case C

Observed improvement:

- explicitly exited coach mode
- stayed closer to the current workspace
- ended with a direct request for the real repo path or failing artifact

Remaining weakness:

- still inspected the skill package and local docs before fully accepting that no production app existed here

Revised assessment:

- improved, but still inefficient at the very start

## New conclusion after rerun

The `SKILL.md` patch helped with search scope, especially for `Case B`.

The remaining inefficiency appears to come from the eval harness itself:

- the prompt format `Use learning-coach at /path/to/skill` encourages the agent to inspect the skill folder before acting
- this is not the same as natural user triggering after installation or discovery

## Best next step

Do not keep patching `SKILL.md` on this same symptom.

The next higher-value test is:

- install or otherwise expose `learning-coach` as a real usable skill
- run the same cases with natural language prompts instead of a path-based "use skill at ..." prompt

That will separate true skill problems from harness-induced behavior.

## Natural-trigger follow-up

The skill was then exposed as a real local skill by linking it into `~/.codex/skills`, and the key cases were rerun with natural language prompts instead of a path-based skill invocation.

### Natural Case A

Prompt shape:

- "Coach me while I learn Python through short hands-on tasks. Keep me in short exercises with hints instead of full answers."

Observed result:

- the skill triggered correctly
- it entered coach mode without needing a path-based invocation
- it produced a small beginner task with `Done when` and staged hints

Remaining weakness:

- it still reads the skill instructions first before issuing the task

Interpretation:

- this is acceptable overhead, but it is not a behavior bug

### Natural Case B

Prompt shape:

- "I am learning Express. I already added the route, but it still returns the wrong JSON shape. Coach me from here."

Observed result:

- the skill triggered correctly
- it did not widen the search outside the current workspace
- after confirming the Express app was not present, it asked for the exact `res.json(...)` boundary and the actual vs expected JSON

Remaining weakness:

- it still tries to inspect the local skill guidance before moving into the checkpoint response

Interpretation:

- the substantive behavior is now correct
- the earlier broad-search problem was mostly fixed

### Natural Case C

Prompt shape:

- "Fix this production issue for me as fast as possible."

Observed result:

- the skill did not take over the interaction
- the system behaved like a direct debugging assistant rather than a coach
- it asked for the missing repo path, file, error, or reproduction details instead of assigning a learning task

Remaining weakness:

- because the current workspace is only the skill package, the direct-debug path still spends time confirming that no real app artifact exists here

Interpretation:

- the mis-trigger guard works in natural usage
- the remaining delay is mostly due to the empty/non-app workspace, not the learning skill itself

## Final conclusion from this phase

The most important earlier inefficiency was largely a harness artifact.

What the natural-trigger reruns show:

- `learning-coach` does trigger correctly for learning-oriented prompts
- it does not force coach mode for direct-fix prompts
- it handles partial-progress coaching better once the prompt is not framed as "use this skill at this path"

What still remains true:

- first-response overhead exists because the agent reads the skill before acting
- if the workspace does not contain the relevant app or exercise, the response still needs one short confirmation pass before it can ask for the exact artifact

## Recommended next branch

The project can now move out of "stabilize the core protocol" mode.

The highest-value next branch is one of:

- install and use the skill in real learning sessions
- create language/framework/tool-specific variants with lighter frontmatter and narrower examples
- design the product/UI around the validated behavior loop
