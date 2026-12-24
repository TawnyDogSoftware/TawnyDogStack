# TawnyDogStack

The definitive stack of skills for development at Tawny Dog Software

## Install

Run either command from the project where you want to use the skills.

Install just the planning skill.

```sh
npx skills add TawnyDogSoftware/TawnyDogStack --skill write-plan
```

Install the full stack for your chosen agents.

```sh
npx skills add TawnyDogSoftware/TawnyDogStack --skill '*'
```

## Skills

### [write-plan](skills/write-plan/SKILL.md)

Try “Let's make a plan for adding organization support.” The agent checks the repository, asks about consequential decisions, and saves an implementation plan that a fresh agent can follow. It follows local planning conventions and defaults to `plans/`. By default, it leaves the plan uncommitted.

You can also invoke the skill directly with `$write-plan` in Codex or `/write-plan` in Claude Code.
