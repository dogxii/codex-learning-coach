# Task Templates

Use these templates to size work so the learner gets fast feedback and real progress.

## General sizing rules

- Target `15-30` minutes per task.
- Each task should unlock one capability, not a whole chapter.
- Each task needs a visible outcome or a command/test result.
- Prefer modifying a small real artifact over answering abstract questions.

## Language study

Use language tasks when the learner is still building fluency with syntax, control flow, data handling, and debugging.

Suggested task shapes:

- Parse input and transform it into a small output.
- Write a function with one edge case that matters.
- Refactor duplicated code into a reusable function.
- Fix a failing test caused by type, scope, or mutation mistakes.
- Read a short script and predict then verify its behavior.

Template:

- `Task`: Implement or fix one small behavior in a script or test file.
- `Done when`: The output is correct for `1-3` sample inputs, or the target test passes.
- `Likely sticking point`: Control flow, mutation, typing, or data shape mismatch.
- `Checkpoint prompt`: "Show me your code or the error, and tell me what you expected to happen."

## Framework study

Use framework tasks when the learner needs mental models for structure and flow, not just syntax.

Suggested task shapes:

- Add one route, page, or endpoint.
- Wire one state transition or user interaction.
- Fetch data and render a loading, success, and error state.
- Split one large component/module into smaller boundaries.
- Fix one bug caused by lifecycle, reactivity, state, or routing confusion.

Template:

- `Task`: Add or repair one narrow feature slice in the existing app.
- `Done when`: One user interaction or request flow works end to end.
- `Likely sticking point`: Data flow, state ownership, lifecycle timing, or file placement.
- `Checkpoint prompt`: "Show me the changed files and the exact runtime behavior."

## Tool study

Use tool tasks when the learner is building command line, build, deployment, linting, testing, or environment fluency.

Suggested task shapes:

- Run a command successfully with the correct flags.
- Explain and edit one config file.
- Reproduce then fix one environment/setup failure.
- Automate a repeated manual step with a small script or command alias.
- Compare two command variants and choose the safer default.

Template:

- `Task`: Make one command or workflow repeatable and understandable.
- `Done when`: The command works, the output is understood, and the learner can explain the key flag or config.
- `Likely sticking point`: Hidden defaults, environment assumptions, path/config mismatch.
- `Checkpoint prompt`: "Paste the command, output, and what you think the important flag does."

## Escalation guidance

If the learner is repeatedly blocked:

- Shrink the scope before increasing explanation depth.
- Keep the artifact real, but reduce the moving parts.
- Preserve the same target capability when possible.

Examples:

- Instead of "build authentication", switch to "submit one hard-coded login form and handle one response state".
- Instead of "learn Docker", switch to "run one image with one mapped port and explain the two relevant flags".
- Instead of "learn async JavaScript", switch to "fetch one URL and print the parsed JSON field you care about".
