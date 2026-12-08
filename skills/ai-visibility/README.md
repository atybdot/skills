# AI visibility

An agent skill that finds out what ChatGPT, Claude, Gemini, Perplexity, Copilot and Google AI tell buyers about a product, traces every wrong or missing answer to the page behind it, explains why competitors get picked instead, fixes those pages, and reruns the same questions to see what moved.

Buyers ask assistants before they search. A ranking report will not tell you that ChatGPT called your product "discontinued", that Gemini recommends a competitor for your best use case, or that Perplexity is quoting a price you changed two years ago. This skill measures those answers, then closes the loop.

The checklist behind it comes from [jam's post on doing AEO yourself](https://x.com/spreadjam/status/2126441489412808894). The prompt cohorts, evidence rules and site checks also draw on jam's [openaeo skill](https://github.com/wespreadjam/openaeo), which is MIT licensed. This skill is an independent implementation, not affiliated with spreadjam.

Part of [atybdot/skills](../../README.md). Install the whole collection or just this skill.

## Install

```bash
npx skills add atybdot/skills --skill ai-visibility
```

That works with Claude Code, Cursor, Codex, OpenCode, Gemini, Copilot and [most other agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Add `-g` to install for every project on the machine.

Then ask your agent something like "why does ChatGPT recommend a competitor when someone asks for the best tool in my category?" The skill triggers on AEO, GEO, LLM SEO, AI share of voice, AI citations, wrong AI answers and AI referral traffic, even when you do not use those words.

## What it does

The skill runs nine steps. Each one has a written finish condition, so the agent does not stop early or invent a number.

| Step | Work | Output |
|---|---|---|
| 0 | Check what the session can run, then write the scope brief | `scope.md` |
| 1 | Build buyer questions from the product's capabilities, in category words and buyer words | `prompts.csv` |
| 2 | Run every prompt on every engine, surface and country, with collection checks | `answers/` + `runs.jsonl` |
| 3 | Score mentions, citations, recommendations, vendorless answers and wrong claims | share of voice with denominators |
| 4 | Trace the top cited pages, read why they win, and trace every wrong claim | `sources.csv` |
| 5 | Fix crawler access, raw HTML pricing, canonicals, schema, dead URLs | site check report |
| 6 | Rewrite weak pages, correct third parties, send outreach | corrected pages and a log |
| 7 | Rank the gaps by prompts affected, intent weight and effort | sorted action table |
| 8 | Ship, wait, rerun the identical prompts, compare to baseline | report |

The loop is the point. Models update, competitors publish, answers drift. The skill plans the rerun before the first fix, measures the noise floor first, keeps prompt wording frozen, and refuses to call a change real until it beats the run-to-run swing and holds in a second run.

## What makes it different

Two prompt cohorts. Every category question is written twice, once in the category's words and once the way a buyer with the problem asks, with the category vocabulary banned by a script check. Brands often win the first and vanish in the second, and that gap is usually the finding.

Evidence or nothing. Every fix cites a prompt, an answer or a check. A fix nothing points to is usually off-topic.

A failed run is not a zero. Error pages, login prompts and cut-off answers are marked as collection failures and rerun. They never enter a rate.

No invented numbers. Every percentage carries its answer count, every citation is read before it ships, ranks below the sample threshold are shown as counts, and prose about the data is recomputed from the raw answers.

## What you get

The run leaves a small evidence pack, not just prose.

- `scope.md` with product, capabilities, pricing, competitors, same-name products, countries, personas, banned words and the business outcome to move.
- `prompts.csv` with discovery and branded prompts tagged by cohort, type, capability, persona, budget, country, language, use case, source and collection date.
- `answers/` with every raw answer and its cited URLs, stored apart from scores so rescoring never needs new runs.
- `runs.jsonl` with one record per answer.
- `sources.csv` with every cited URL, its domain, type and the prompts that produced it.
- `shipped.md` with what went live and when.
- An action table with prompt counts, evidence, effort, score, owner and status.
- A report where every percentage carries its answer count and every change ties to a fix.

## The scripts

Three small tools ship with the skill. They run locally, need no API key, and print plain text you can paste into a report.

### `scripts/score_runs.py`

Counts mentions, citations and recommendations separately, reports the vendorless rate, splits by engine, surface, cohort and prompt type, and prints the gaps. It also prints the run-to-run swing, which is what you compare a later run against.

```bash
python scripts/score_runs.py runs.jsonl --prompts prompts.csv \
  --brand "Ledgerly=ledgerly.example" \
  --competitor "FreeAgent=freeagent.com" \
  --competitor "Xero=xero.com"
```

Compare against an earlier run, or split by cohort:

```bash
python scripts/score_runs.py new_runs.jsonl --baseline old_runs.jsonl --prompts prompts.csv --brand ...
python scripts/score_runs.py runs.jsonl --prompts prompts.csv --brand ... --by cohort
```

Only discovery prompts feed share of voice. Branded prompts feed the accuracy section, where every wrong price, feature or integration gets checked against `scope.md`.

### `scripts/site_check.py`

Checks whether AI can reach and read the site: robots.txt per bot and per host, CDN responses to each crawler, text in the raw HTML, prices as plain text, schema, canonicals, `llms.txt`, sitemap dates, and up to 40 key pages for errors, `noindex`, bad canonicals and empty pages.

```bash
python scripts/site_check.py example.com --pricing /pricing --crawl 40 --out site-check.json
```

Adapted from openaeo's `site_check.py`, MIT licensed.

### `scripts/check_access.sh`

A quick curl-based check for one URL, and the server log side: which AI crawlers actually visit, which pages they read, and which requests fail.

```bash
scripts/check_access.sh access https://example.com / /pricing /docs
scripts/check_access.sh raw https://example.com /pricing 'per month|\$[0-9]+|free plan'
scripts/check_access.sh logs /var/log/nginx/access.log
```

Many crawlers do not run JavaScript, so a price that only a script writes is invisible to them. This is why access work comes before content work in the loop.

## How it is built to stay honest

Most AI search advice is a checklist. This skill is measurement first, and it has opinions about evidence.

- Mention, citation and recommendation are scored separately and never merged into one number. A model can name you and still send the buyer to a competitor.
- "Alternatives to X" answers do not count as a recommendation of X, and a passing mention is not a pick.
- Every discovery cell runs at least three times. One answer is a sample, not a result.
- The buyer-words cohort is checked against a banned-word list by script, because a hand-written prompt quietly reintroduces the category's vocabulary.
- Brand detection strips URLs and citation labels first, so `utm_source=openai` does not become a brand mention.
- Explanations of why a model trusts a page are labelled as hypotheses until a test supports it.
- Untested engines, countries and personas are left out of every claim. The scope section names what was actually run.
- The skill forbids fake reviews, hidden text, invented benchmarks and astroturfed threads. Models and moderators catch them, and the brand pays.
- A rerun uses identical prompt wording, surfaces and settings, or it is not a rerun.

## Developer tools get a second track

When the product is an SDK, CLI, framework, package or database, coding agents choose it and write the install command. One stale line in the docs loses the install. The skill loads `references/devtool-track.md` and tests real setup tasks in clean projects with Claude Code, Cursor and other agents, then runs the code those agents wrote. It also asks an agent with no web access what it would write from memory, because old blog posts are where bad install commands come from.

## What is in the folder

```
SKILL.md                          the loop, nine steps with finish conditions
references/
├── prompt-research.md            cohorts, capabilities, angles, banned words, frozen ids
├── scoring.md                    detection traps, labels, rank thresholds, competitor discovery
├── site-readiness.md             robots per host, CDN, identity, duplicates, indexes
├── content-and-actions.md        evidence gate, action types, page types, review checklist
├── measurement.md                AI referrals, UTMs, self-reported source, baselines
├── templates.md                  prompt CSV, source table, buyer page, outreach, action card, report
└── devtool-track.md              testing agents that install and use your tool
scripts/
├── score_runs.py                 share of voice, cohort split, gaps, baseline comparison
├── site_check.py                 crawler access, raw HTML, schema, sitemap, crawl sample
└── check_access.sh               quick URL checks and log analysis
```

## License

[MIT](../../LICENSE), except `scripts/site_check.py`, which is adapted from openaeo and keeps its MIT notice.

## Credit

The step list comes from [jam (@spreadjam), "yeah we can handle AEO ourselves"](https://x.com/spreadjam/status/2126441489412808894), posted 28 November 2026. The post lays out what handling AEO in house actually involves, then sells the done-for-you version.

The prompt cohorts, evidence rules and site checks also draw on jam's [openaeo skill](https://github.com/wespreadjam/openaeo), released under the MIT license.

This skill is an independent, unaffiliated implementation. It keeps the list, gives each step a finish condition so an agent can tell when it is done, moves the counting rules into `scripts/score_runs.py`, and adds the crawler checks, the templates in `references/` and the developer tool track. Nothing here is endorsed by or connected to spreadjam.
