# AI visibility loop

[![skills.sh](https://img.shields.io/badge/skills.sh-npx_skills_add-000000?style=flat-square&logo=vercel&logoColor=white)](https://skills.sh/atybdot/skills)
[![validate](https://github.com/atybdot/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/atybdot/skills/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/atybdot/skills?style=flat-square)](https://github.com/atybdot/skills/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-0a0a0a?style=flat-square)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/atybdot/skills?style=flat-square)](https://github.com/atybdot/skills/commits/main)

An agent skill that finds out what ChatGPT, Claude, Gemini, Perplexity and Google AI tell buyers about a product, traces every wrong or missing answer to the page behind it, fixes that page, and reruns the same questions to see what moved.

Buyers ask assistants before they search. A ranking report will not tell you that ChatGPT called your product "discontinued", that Gemini recommends a competitor for your best use case, or that Perplexity is quoting a price you changed two years ago. This skill measures those answers, then closes the loop.

## Install

```bash
npx skills add atybdot/skills
```

Choose `ai-visibility-loop` when the CLI asks. To install only this skill, for one agent:

```bash
npx skills add atybdot/skills --skill ai-visibility-loop -a claude-code
```

The CLI handles Claude Code, Cursor, Codex, OpenCode, Gemini, Copilot and [most other agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Add `-g` to install for every project on the machine.

### Claude Code plugin

The same skill ships as a Claude Code plugin. The marketplace name is `atybdot-skills` and the plugin name is `visibility`, so the skill runs as `/visibility:ai-visibility-loop`.

```bash
/plugin marketplace add atybdot/skills
/plugin install visibility@atybdot-skills
```

Plugin users update with `/plugin` after a version bump in `.claude-plugin/plugin.json`. If you only use the skills CLI, updates come from `npx skills update`.

Then ask your agent something like "why does ChatGPT recommend a competitor when someone asks for the best tool in my category?" The skill triggers on AEO, GEO, LLM SEO, AI share of voice, AI citations, wrong AI answers and AI referral traffic, even when you do not use those words.

## What it does

The skill runs nine steps. Each one has a written finish condition, so the agent does not stop early or invent a number.

| Step | Work | Output |
|---|---|---|
| 0 | Check what the session can actually run, then write the scope brief | `scope.md` |
| 1 | Collect real buyer questions from calls, tickets, Reddit, reviews | `prompts.csv` |
| 2 | Run every prompt on every engine, surface and country | `runs.jsonl` + raw answers |
| 3 | Score mentions, citations, recommendations and wrong claims | share of voice with denominators |
| 4 | Trace the top cited pages and every wrong claim to its source | `sources.csv` |
| 5 | Fix crawler access, raw HTML pricing, canonicals, dead URLs | access report |
| 6 | Rewrite weak pages, correct third parties, send outreach | corrected pages and a log |
| 7 | Rank the gaps by prompts affected, intent weight and effort | sorted action table |
| 8 | Ship, wait, rerun the identical prompts, compare to baseline | report |

The loop is the point. Models update, competitors publish, answers drift. The skill plans the rerun before the first fix, keeps prompt wording frozen, and refuses to call a change real until it is larger than the run-to-run swing in the baseline and holds in a second run.

## What you get

The run leaves a small evidence pack, not just prose.

- `scope.md` with product, pricing, competitors, countries, personas and the business outcome to move.
- `prompts.csv` with discovery and branded prompts tagged by type, persona, budget, country, language, use case, source and collection date.
- `runs.jsonl` with one record per answer, raw answers stored separately so rescoring never needs new runs.
- `sources.csv` with every cited URL, its domain, type and the prompts that produced it.
- An action table with prompt counts, effort, score, owner and status.
- A report where every percentage carries its answer count.

## The scripts

Two small tools ship with the skill. They run locally, need no API key, and print plain text you can paste into a report.

### `scripts/score_runs.py`

Counts mentions, citations and recommendations separately, then prints share of voice with its denominator, a breakdown by engine and surface, and a list of gaps. It also prints the run-to-run swing, which is what you compare a later run against.

```bash
python scripts/score_runs.py runs.jsonl \
  --brand "Ledgerly=ledgerly.example" \
  --competitor "FreeAgent=freeagent.com" \
  --competitor "Xero=xero.com"
```

Compare against an earlier run, or split by country:

```bash
python scripts/score_runs.py new_runs.jsonl --baseline old_runs.jsonl --brand ... --competitor ...
python scripts/score_runs.py runs.jsonl --brand ... --by country
```

Only discovery prompts feed share of voice. Branded prompts feed the accuracy section, where every wrong price, feature or integration gets checked against `scope.md`.

### `scripts/check_access.sh`

Checks whether AI crawlers can reach the site at all, whether the facts survive in raw HTML, and which bots are actually showing up in the logs.

```bash
scripts/check_access.sh access https://example.com / /pricing /docs
scripts/check_access.sh raw https://example.com /pricing 'per month|\$[0-9]+|free plan'
scripts/check_access.sh logs /var/log/nginx/access.log
```

Many crawlers do not run JavaScript, so a price that only a script writes is invisible to them. This is why access work comes before content work in the loop.

## How it is built to stay honest

Most AI search advice is a checklist. This skill is measurement first, and it has opinions about evidence.

- Mention, citation and recommendation are scored separately and never merged into one number. A model can name you and still send the buyer to a competitor.
- Every discovery cell runs at least three times. One answer is a sample, not a result.
- Explanations of why a model trusts a page are labelled as hypotheses until a test supports them.
- Untested engines, countries and personas are left out of every claim. The scope section names what was actually run.
- The skill forbids fake reviews, hidden text, invented benchmarks and astroturfed threads. Models and moderators catch them, and the brand pays.
- A rerun uses identical prompt wording, surfaces and settings, or it is not a rerun.

## Developer tools get a second track

When the product is an SDK, CLI, framework, package or database, coding agents choose it and write the install command. One stale line in the docs loses the install. The skill loads `references/devtool-track.md` and tests real setup tasks in clean projects with Claude Code, Cursor and other agents, then runs the code those agents wrote.

## Repo layout

```
skills/ai-visibility-loop/
├── SKILL.md                  # the loop, nine steps with finish conditions
├── references/
│   ├── templates.md          # prompt CSV, source table, buyer page, outreach email, action table, report
│   └── devtool-track.md      # testing agents that install and use your tool
└── scripts/
    ├── score_runs.py         # share of voice, gaps, baseline comparison
    └── check_access.sh       # AI crawler access, raw HTML facts, log analysis
.claude-plugin/               # Claude Code plugin and marketplace manifests
skills.sh.json                # grouping for the skills.sh repo page
opencode.json                 # loads skills/ while this repo is open in opencode
scripts/validate.sh           # the check CI runs
```

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first, and run `./scripts/validate.sh` before you push. The checker verifies frontmatter, that each skill name matches its directory, that every file a `SKILL.md` points at exists, and that JSON, Python and shell files parse. CI runs the same script, confirms `npx skills add . --list` still finds the skill, and fails a pull request that changes a skill without bumping the plugin version.

## License

[MIT](LICENSE). Use it, fork it, ship it inside a client engagement.
