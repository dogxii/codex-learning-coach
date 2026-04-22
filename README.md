# Codex Learning Coach

A Codex skill for immersive programming study through short task loops, progressive hints, and evidence-based feedback.

Teach by doing. Keep the learner in the editor. One task, one checkpoint, one next move.

## What It Does

- gives one micro-task at a time
- keeps hints progressive: `nudge`, `deeper hint`, `show me`
- grounds feedback in visible progress instead of generic praise
- works for languages, frameworks, and tools
- exits coach mode when the user wants direct execution

## Install

Link the skill into your local Codex skills directory:

```bash
ln -sfn "$(pwd)/learning-coach" ~/.codex/skills/learning-coach
```

## Use

Example prompts:

- `Coach me while I learn Python through short hands-on tasks. Keep me in short exercises with hints instead of full answers.`
- `I am learning Express. I already added the route, but it still returns the wrong JSON shape. Coach me from here.`
- `Coach me while I learn Docker through short hands-on tasks.`
- `Fix this production issue for me as fast as possible.`

The intended behavior:

- learning requests trigger coach mode
- direct-fix requests do not get forced into pedagogy

## Validate

Run the local dependency-free validator:

```bash
python3 scripts/validate_skill_basic.py learning-coach
```

## Repo Layout

- `learning-coach/`
  - the skill itself
- `scripts/`
  - local validation tooling
- `docs/`
  - roadmap, eval checklist, and evaluation notes

## Status

The core coaching protocol has been validated through both path-based and natural-trigger local evals. The next step is real usage in actual learning sessions.
