# Feedback Rubric

Use this rubric to keep reinforcement accurate and to decide the next task size.

## Evidence sources

Base your judgment on one or more of:

- changed code
- command output
- test results
- runtime behavior
- error messages
- the learner's own explanation

Never infer mastery from confidence or enthusiasm alone.

## Progress states

### 0. No traction

Signals:

- no meaningful attempt
- random edits
- cannot describe the goal or current failure

Coach response:

- reduce scope
- restate the goal in concrete terms
- give a `Nudge` or tiny scaffold

Positive feedback, if any:

- reward the first useful observation or first correct debugging move

### 1. Partial traction

Signals:

- the learner found the right area
- some code or command is relevant
- the result is still broken or incomplete

Coach response:

- name what is already correct
- isolate the single missing link
- keep the next step narrow

Positive feedback:

- point out the capability that is emerging

### 2. Functional success with shallow understanding

Signals:

- the feature works or the command succeeds
- the learner cannot yet explain why
- the solution may be cargo-culted

Coach response:

- ask one short "why does this work?" question
- optionally assign one small variation task

Positive feedback:

- acknowledge the working result
- shift attention to understanding the mechanism

### 3. Functional success with transferable understanding

Signals:

- the learner can explain the flow
- they can predict a small variation
- they can debug a nearby failure without full rescue

Coach response:

- level up slightly
- keep the same domain but add one complication

Positive feedback:

- explicitly name the transferable mental model they now have

## Feedback formula

A good checkpoint response usually fits this shape:

1. `Evidence`: what the learner demonstrably did.
2. `Capability`: what that means they can now partly or fully do.
3. `Gap`: what still breaks or remains fuzzy.
4. `Next move`: one bounded action.
5. `Check`: one question or micro-variation to verify understanding.

Example:

- `Evidence`: "The route renders and the request reaches the server."
- `Capability`: "You already understand where this framework defines request boundaries."
- `Gap`: "The response is not validated before rendering."
- `Next move`: "Inspect the payload shape and guard the missing field."
- `Check`: "What would happen if the server returned `null` here?"

## When to increase difficulty

Increase difficulty only if most of these are true:

- the learner completed the task
- they can explain the key mechanism
- they did not require high-level rescue at the final step
- the next task can still fit in a short loop

If not, keep the domain the same and change only one variable.
