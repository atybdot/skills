# AGENTS.md

Guidance for coding agents working in this repository. `CLAUDE.md` imports this file, so put repository facts here and do not keep a second copy.

## What this repository is

Agent skills for finding out what AI assistants say about a product and fixing the answer. The repository ships one skill, `ai-visibility-loop`, three ways:

- `npx skills add atybdot/skills`, the open [skills CLI](https://github.com/vercel-labs/skills), which copies the skill folder into an agent's skills directory.
- The Claude Code plugin `visibility`, served by the marketplace in `.claude-plugin/marketplace.json`. Users add it with `/plugin marketplace add atybdot/skills` and invoke the skill as `/visibility:ai-visibility-loop`.
- Direct use, by copying `skills/ai-visibility-loop/` into a project.

There is no build step. Skills are Markdown. The two scripts in the skill are Python standard library and bash, and neither needs a package install.

## Structure

```
skills/<skill-name>/SKILL.md      entry point, YAML frontmatter plus the instructions
skills/<skill-name>/README.md     the same skill written for people
skills/<skill-name>/references/   detail the agent reads on demand
skills/<skill-name>/scripts/      tools the agent runs
skills.sh.json                    grouping for the repo page on skills.sh
opencode.json                     loads skills/ while this repo is open in opencode
```

The root `README.md` describes the collection and lists each skill in one line. It never explains a single skill in depth; that belongs in the skill's own `README.md`.

Each skill folder ships on its own. A file the skill needs must live inside that folder, because the installer copies nothing else.

## Changing a skill

1. Edit the files under `skills/`.
2. Bump `version` in `.claude-plugin/plugin.json` in the same commit. `claude plugin update` compares that number and nothing else, so a change shipped without a bump reports "already at the latest version" and never reaches plugin users.
3. Run the checks:

```bash
./scripts/validate.sh
claude plugin validate .
claude plugin validate .claude-plugin/plugin.json
```

`validate.sh` checks frontmatter, that `name` matches its directory, that every `references/`, or `scripts/` path named in `SKILL.md` exists, that JSON parses and that Python and shell files compile. CI runs it, then runs `npx skills add . --list` to confirm the CLI still discovers the skill, and fails a pull request that changes `skills/` without bumping the plugin version.

## Writing a skill

- The `description` is what gets a skill loaded. It loads on every turn, so keep it to plain sentences saying what the skill does and when it applies, in the words a person would use.
- Number the steps only when they run in order. Give each step a finish condition, so an agent can tell when it is done instead of stopping at the first plausible answer.
- Keep evidence apart from scores. Save raw answers so a rescoring never forces a new collection run.
- State facts and numbers. Cut adjectives, motivational openers and sentences that could appear unchanged in another project's docs.
- Sentence case headings, straight quotes, no em dashes. En dashes only in numeric ranges.
- Keep the skill honest about the legal and ethical line. It measures; it does not fake reviews, hide text or invent benchmarks.

## Commit style

One skill or one fix per commit. Say what changed and why the change is needed. Do not commit run artifacts (`scope.md`, `prompts.csv`, `runs.jsonl`, `sources.csv`); they are ignored on purpose.
