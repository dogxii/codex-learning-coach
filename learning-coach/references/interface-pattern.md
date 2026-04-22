# Interface Pattern

Use this pattern if you are implementing a product, prompt flow, or UI around the skill.

## Recommended layout

The default learning surface should have three parts:

- a lightweight task panel
- the real workspace
- an AI checkpoint panel

## Why this layout works

### Task panel

Purpose:

- create direction
- reduce cognitive overhead
- keep only one active objective visible

Recommended contents:

- current task
- done-when criteria
- hint controls such as `nudge`, `deeper hint`, `show me`
- current streak or progress marker

Avoid:

- long curricula on the main screen
- multiple simultaneous required tasks
- large theory blocks

### Real workspace

Purpose:

- preserve immersion
- keep learning tied to real building and debugging

This should be where the learner spends most of the time:

- editor
- terminal
- browser preview
- running tests

Avoid replacing the workspace with a chat-heavy interface.

### AI checkpoint panel

Purpose:

- provide analysis without breaking flow
- turn raw work into clear next moves

Recommended inputs:

- current code or changed files
- error output
- test output
- screenshot or runtime description
- one-sentence learner reflection

Recommended outputs:

- what is working
- one key gap
- next move
- why it matters
- optional hint

## Interaction rules

- Default to short cycles with fast return to the workspace.
- Make explicit answers easy to request, but not the default.
- Prefer automatic workspace inspection over asking the learner to paste large artifacts.
- Use checkboxes for orientation, not for mastery claims.
- Show progress as capability growth, not only task count.

## Best default product shape

If you must pick one default pattern, use:

- `Task card` for direction
- `Live workspace` for action
- `Checkpoint submit` for AI feedback

This is usually better than:

- a pure checklist app
- a pure prompt box
- a long conversational tutor UI

The learner should feel like they are building something with a coach nearby, not attending a lecture in a chat window.
