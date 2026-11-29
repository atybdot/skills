# Agent skills

[![skills.sh](https://img.shields.io/badge/skills.sh-npx_skills_add-000000?style=flat-square&logo=vercel&logoColor=white)](https://skills.sh/atybdot/skills)
[![validate](https://github.com/atybdot/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/atybdot/skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-0a0a0a?style=flat-square)](LICENSE)

Skills I use with AI coding agents. Each one is a folder under `skills/` with a `SKILL.md`, and each installs on its own.

The bar for adding one: the domain has a real method, the agent gets it wrong without help, and the skill can say when the answer is complete.

## Install

```bash
npx skills add atybdot/skills
```

Choose a skill when the CLI asks, or name one directly:

```bash
npx skills add atybdot/skills --skill ai-visibility-loop -a claude-code
```

The CLI handles Claude Code, Cursor, Codex, OpenCode, Gemini, Copilot and [most other agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Add `-g` to install for every project on the machine.

Claude Code plugin users can add the marketplace instead:

```bash
/plugin marketplace add atybdot/skills
/plugin install visibility@atybdot-skills
```

## Skills

- [**ai-visibility-loop**](skills/ai-visibility-loop/README.md): Measures what ChatGPT, Claude, Gemini, Perplexity and Google AI say about a product, traces each wrong or missing answer to the page behind it, fixes that page, and reruns the same questions to check what moved.

## Structure

```
skills/
└── ai-visibility-loop/
    ├── SKILL.md            entry point, loaded by the agent
    ├── README.md           the same skill, written for people
    ├── references/         detail the agent reads on demand
    └── scripts/            tools the agent runs
.claude-plugin/             Claude Code plugin and marketplace manifests
skills.sh.json              grouping for the repo page on skills.sh
```

Each skill folder ships on its own. Anything a skill needs lives inside it, because the installer copies nothing else.

## Adding a skill

One folder per skill under `skills/`, with `SKILL.md` for the agent and `README.md` for people. Keep the root README to a list and one line per skill, since it describes the collection, not the work.

Run the checks before pushing:

```bash
./scripts/validate.sh
claude plugin validate .
```

`validate.sh` checks frontmatter, that each `name` matches its directory, that every file a skill points at exists, that the plugin and marketplace manifests agree, and that JSON, Python and shell files parse. If you changed a skill, bump `version` in `.claude-plugin/plugin.json`, because Claude plugin users only receive an update when that number changes.

## License

[MIT](LICENSE)
