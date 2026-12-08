---
name: ai-visibility
description: Measure what ChatGPT, Claude, Gemini, Perplexity, Copilot and Google AI say about a product, trace each wrong or missing answer to the page behind it, explain why competitors get picked instead, fix those pages, and rerun the same questions. Use whenever the user mentions AEO, GEO, LLM SEO, AI search visibility, AI share of voice, getting recommended by AI, AI citations, AI referral traffic, AI quoting a wrong price or feature, or asks why AI does not mention their brand, even if they use none of those terms. Also use when a developer tool owner wants coding agents such as Claude Code or Cursor to recommend their tool and install it correctly.
---

# AI visibility

Buyers ask AI assistants before they search Google. A wrong or missing answer costs customers, and no ranking report shows it. This skill finds out what the assistants say, traces each answer to the pages behind it, fixes those pages, and reruns the same questions to see what moved.

The work is a loop. Models update, competitors publish and answers drift, so plan the rerun before the first fix.

## Terms

Later steps use these words without redefining them.

- **Discovery prompt.** A question that does not name the product, such as "best invoicing app for freelancers". It measures whether buyers who have never heard of the product hear about it.
- **Branded prompt.** A question that names the product or company. It measures whether what AI says about the product is true. Branded prompts never count toward visibility scores, because a buyer who types your name already knows you.
- **Category words.** A discovery prompt written in the words the category uses about itself, such as "best authentication API for B2B SaaS".
- **Buyer words.** A discovery prompt written the way someone with the problem asks, with the category's vocabulary banned, such as "my password reset emails keep going to spam". Category and buyer prompts are reported apart, never pooled. The gap between them is usually the biggest finding.
- **Cohort.** The category words set or the buyer words set. Every discovery prompt belongs to one.
- **Capability.** One thing the product does, taken from its own site or docs. Every discovery prompt is pinned to at least one capability, so a capability that never produces an answer naming the product stands out.
- **Surface.** How an answer was produced. App is the real consumer product a buyer uses. API is a model called directly. Agent is a coding agent such as Claude Code or Cursor. Apps add search, memory and system prompts that the API lacks, so surfaces answer differently. Label every run with its surface, and trust the app when surfaces disagree.
- **Cell.** One prompt on one engine, one surface and one country.
- **Run.** One answer from one cell. A run is a sample. A single run is never a result.
- **Mention.** The product name appears in the answer.
- **Citation.** The answer links a page on the product's own domain.
- **Recommendation.** The answer presents the product as a good choice the reader could pick. A model can mention you and still send the buyer to a competitor, so score the three signals separately and never merge them into one number. In an "alternatives to X" answer, X itself is not recommended.
- **Vendorless answer.** An answer that recommends no product at all. These questions are unclaimed, and often the cheapest to win.
- **Share of voice.** The product's count divided by the count for every product in the same set of answers. Report it three times, once for mentions, once for citations and once for recommendations. Print the denominator and the answer count beside every figure. `scripts/score_runs.py` applies the counting rules.
- **Collection failure.** An answer that is not an answer, or not this product's answer. An error page, a login prompt, a cut-off response, an answer about a different company with the same name. It is not a zero, and it is never scored as "not named".
- **Gap.** A finding backed by evidence. The product is absent, mentioned but not recommended, recommended for the wrong use case, or described wrongly.

## Working rules

- Keep the evidence. Save every prompt, full answer, cited URL, date, engine, surface, country and error. Store raw answers apart from scores, one file per run, so a change in scoring never forces new runs.
- A count of what a detector found is a floor, not the size of the population. Brand matchers miss mentions. Check a sample by hand before you quote a total.
- A missing value is not a failing value. Collection failures are marked, rerun and reported; they never enter a rate.
- Split before pooling. Engines, cohorts, countries, personas and capabilities behave differently. Report the splits first.
- Separate what you observed from what you assumed. A missing input becomes a written assumption.
- Report the scope you tested. Name the engines, countries and personas that were actually run. Leave untested ones out of every claim.
- Treat explanations as hypotheses. "AI trusts this page because it has original data" stays a hypothesis until a test supports it.
- Read share of voice as visibility in answers. It does not measure market share or customer preference.
- Win with accurate, useful pages. Publish true and current facts, honest comparisons and benchmarks that show their method. Send outreach under your real identity and state your affiliation. Fake reviews, hidden text, invented benchmarks and astroturfed threads put the brand at risk, because models and moderators catch them.
- Never print your own research as published evidence. "Demand research confirms buyers are searching for X" cannot be checked by a reader. Internal data shapes what you write, it is not a citation.
- A human reviews facts, tone and claims before anything goes live. The author owns that check, even when an agent wrote the draft.
- Handle customer data with care. Strip names and personal details from prompts built from calls and tickets.
- Use only location and account methods the platform's terms allow.

## Step 0. Check capability and write the scope brief

Find out what this session can run before collecting data. Check for API keys for OpenAI, Anthropic and Google, access to the consumer apps, web search, a shell with curl, and the user's analytics, Search Console and server logs.

Tell the user what each missing item costs. For example:

- No consumer-app access means app behaviour is unmeasured. Label results as API or web-search samples.
- No access from other countries means results describe one country.
- No analytics means fixes cannot be tied to signups or demos.

With only web search and a shell, run the technical audit, source tracing, content fixes and a small manual sample. Start with the smallest setup that produces reliable evidence. A larger program adds SERP data from DataForSEO or SerpAPI, a crawler such as Screaming Frog, backlink data from Ahrefs or Semrush, GA4 or PostHog, Bing Webmaster Tools, a database for thousands of prompts and answers, and one person who owns the loop.

Write `scope.md` with these fields.

- Product name, one-line description and official domains, including docs, blog and help hosts.
- Category and the jobs buyers hire it for.
- Capabilities, one line each, with the page that shows it.
- Current pricing and plan limits.
- Three to eight known competitors.
- Other companies or products with the same name, with their domain and a few words that only describe them.
- The category's own vocabulary, and the banned-word list for buyer-words prompts.
- Target countries and languages.
- Buyer personas, company sizes and budgets.
- Platforms to test, the surfaces, and the baseline date.
- The business outcome to move, such as qualified visits, signups, trials or demos.
- The last 30 days of AI referrals, AI-attributed signups and self-reported AI answers, if the user has them. `references/measurement.md` shows where to find each.

Ask the user for anything that blocks work. Write every other gap into the file as an assumption and continue.

If the product is an SDK, API, CLI, framework, package, database or other developer tool, read `references/devtool-track.md` now and run it alongside steps 2 to 8. Coding agents pick tools and write install commands, so one stale line in the docs can lose an install.

Done when `scope.md` exists, every field is filled or marked assumed, and the capability check names what each missing tool limits.

## Step 1. Build the prompt set

The prompt set is the instrument. Every number after it is a measurement taken with it, so a wrong set gives a confident answer to the wrong question.

1. Write down what the product actually does, as capabilities, jobs and pain points, from its own site and docs. One line each, with the source page.
2. Group them into buyer-intent categories, one capability or intent each, distinct, in the buyer's words. A narrow product has 8 to 10. A broad one has 15 to 20.
3. Write about five questions per category, each from a different angle: a superlative, a use case, a feature, a persona, and a budget or constraint. Every "best X" gets a real constraint from the buyer's world, such as team size, budget, stack, industry or country. "Best CRM?" is a coin toss. "Best CRM for a 6 person agency that lives in Gmail" is a buyer.
4. Split every category prompt into two versions where it fits. One in category words. One in buyer words, with the category's product words banned. Write the banned list down, including every vendor name, and check every buyer-words prompt against it with a script, not by eye. Situation nouns the asker already lives with stay allowed, such as their CRM, phone system or framework.
5. Collect the buyer's words from sales calls, win and loss notes, support tickets, onboarding emails, customer interviews, Reddit, Hacker News, Slack and Discord communities, GitHub discussions, YouTube comments, and G2 or Capterra reviews. Use keyword tools only as a coverage check. Never turn a keyword into a prompt.
6. Tag every prompt with id, cohort, text, type, capability, persona, budget, country, language, use case, source with collection date, and branded yes or no. Keep branded and discovery prompts in separate sets. `references/templates.md` section 1 has the CSV layout.
7. Keep head-to-head competitor prompts few, or report them as their own type. An answer comparing two named products rarely adds a third, so a set full of them makes the product look weaker than it is.
8. Fix the country and language before research, and write in the target language. Translating English prompts gives you English questions in another language. Any automated check on prompt shape must be relaxed for languages other than English.
9. Freeze the set. Ids and text stay byte-identical across runs. Add new prompts with new ids and report them as a new cohort until they have their own history.
10. Start with a pilot of about 40 prompts that differ in intent. Run the pilot through step 2, read the answers, repair the set, then expand to hundreds if budget and tooling allow.

Cover these question types: best X for Y, X vs Y, alternatives to X, pricing and whether X is worth it, use case and workflow, problem with no product named, evaluation of security, reliability, integrations, migration and support, and implementation.

Read `references/prompt-research.md` for the checks that keep the set honest: banned-word enforcement, capability pinning, vertical skew, demand contamination and template leaks.

Done when `prompts.csv` holds every prompt with every tag filled, every discovery prompt is pinned to a capability and every capability has at least one prompt, no discovery prompt names the brand, the banned-word check prints no hits, the discovery set covers every question type above, and the branded set covers price, plans, features, integrations, company identity and confusion with similarly named products.

## Step 2. Run the prompts

Build the matrix from every prompt, the engines ChatGPT, Claude, Gemini, Perplexity, Copilot and Google AI Overviews or AI Mode, every surface available, and every target country.

Size the run before collecting:

| Purpose | Prompts | Engines | Answers |
|---|---|---|---|
| quick check against competitors | 18 | 2 to 3 | about 50 |
| hand audit for a founder | 20 to 30 | 2 | 40 to 60 |
| full audit | 190 to 240, in both cohorts | 4 to 6 | 760 to 1,400 |

Two engines is the minimum worth reporting. ChatGPT plus one Google surface covers most buyers.

- Run each discovery cell at least 3 times. When the budget is short, cut prompts and keep the 3 runs.
- Run each branded cell once, then rerun any cell that shows a wrong claim, to confirm the claim repeats.
- Keep retries apart from first results. An unfavorable answer stays in the data.
- Save the exact prompt, the full answer, engine, model or version when visible, surface, country, language, date, run index, test conditions such as logged in or out, each cited URL with its title, and every error or failed run. Leave credentials out.

Collect from the consumer app when you can. API answers are not what buyers see, because the apps add search, memory and their own instructions.

- Use a temporary or no-history chat, so the user's history and memory do not steer the answer. A logged-out window is a different surface: label it.
- Set the app's location to the market and record it.
- Copy with the app's own copy button, which keeps the links.
- For an agent surface such as Claude Code, start from an empty temporary folder and give it only the prompt. An agent inherits the user's `CLAUDE.md`, memory and project files, any of which can name the product. If a clean session is impossible, label that column "possibly contaminated".
- Before a large run, smoke-test two prompts per engine and read the raw output. Check the answer is complete and the cited sources are there.

Check that every answer is an answer before scoring. Rerun any answer that is an error message, a permission or login prompt, a one-line preamble, cut off at a limit, a how-to that lost its steps, or about a different company with the same name. Mark it as a collection failure, not as "brand not named".

If a surface has to change, for example an API standing in for an app or one Google surface for another, label it in the report and break the series. Never compare a period on one surface with a period on the other.

Save the raw answer to `answers/<engine>/<prompt-id>.md`, with the prompt, date, country, surface and the cited URLs in order. Score from those files, never from a summary of them. Record each run as one line of `runs.jsonl`.

```json
{"run_id": "r2", "prompt_id": 2, "branded": false, "cohort": "buyer", "engine": "chatgpt", "surface": "app",
 "country": "UK", "run_date": "2026-11-28", "run_index": 1,
 "mentioned_brands": ["FreeAgent", "Xero", "Ledgerly"], "recommended_brands": ["FreeAgent"],
 "cited_urls": ["https://example-review.com/best-uk-invoicing"],
 "position": null, "list_size": 3, "searched": true,
 "claims": [{"field": "price", "text": "from $29/month", "correct": false}]}
```

`mentioned_brands` lists brands in the order they appear. `recommended_brands` lists the brands the answer presents as a good choice, in the order given. `position` is the tracked product's place in that recommended list, null when absent. `searched` is true when the answer carries links, which usually means the engine searched rather than answered from memory. `claims` holds every price, feature, limit or integration claim about the product, checked against `scope.md`. The required fields are listed at the top of `scripts/score_runs.py`.

If you keep a record only to show why a cell is missing, set `collection_error` to true or to the reason. The scorer excludes it from every rate and prints the count.

Done when every cell holds 3 saved runs or a logged failure with its reason, every collection failure is marked and rerun, the raw answers are saved, and `runs.jsonl` holds one record per run.

## Step 3. Score the runs

Read each saved answer and fill the scored fields of its record. Those are `mentioned_brands`, `recommended_brands`, `position`, `list_size`, `cited_urls`, `searched` and `claims`. Note the use case or persona the answer ties the product to, and the sentiment, when either changes what you would fix.

Run the scorer with the prompt set, so it can split by cohort and type.

```bash
python scripts/score_runs.py runs.jsonl --prompts prompts.csv --brand "Ledgerly=ledgerly.example" \
  --competitor "FreeAgent=freeagent.com" --competitor "Xero=xero.com"
```

It prints the three shares of voice with their denominators, the vendorless rate, a breakdown by engine, surface, cohort and type, and the findings below. Add `--by cohort` or `--by country` to change the main split. Read the output and list each of these as a gap, with prompt ids.

- Competitors are recommended and the product is absent.
- The product is mentioned and not recommended. The assistant knows you and does not trust you, which needs a different fix from being unknown.
- The product is cited and not recommended. The assistant read your page and picked a rival, so the page supplied facts but not the case for choosing you.
- Nobody is recommended, or the answer hedges with "it depends". Nobody owns these answers yet, so they are the cheapest to win.
- The product is recommended for the wrong use case.
- A cell is unstable. Report it as unstable.
- Results differ across engines, cohorts, countries or personas.
- A brand appears that is not on the tracked list.

For every discovery prompt where the product was not recommended, assign exactly one label: open ground, not in the running, cited not picked, named not picked, or wrong facts. Each label has a different fix, so the count of labels is the outline of the plan. `references/scoring.md` defines them.

Build the competitor list from the answers, not from memory. A new name can be a competitor, an adjacent product, a product the brand owns, or a different company with the same name. Admit it when its own domain is cited next to the name or the name appears in several distinct answers, and resolve its domain from the cited sources rather than guessing the suffix. Rescan the stored answers with the new list. No new collection is needed if the raw text is kept.

Before you headline a rank or a percentage, check the sample can carry it. If the run has fewer than 30 answers, fewer than 3 answers citing the product, or only one engine, show raw counts and say "too few answers to rank". A position of 5 in a list of 5 is barely a mention, so read mean position with that in mind.

Read `references/scoring.md` for the detection traps before you trust a count. Names inside URLs, inline citation labels such as "(linkedin.com)", accented letters, a second company with the same name, and the brand's own sub-products all produce wrong totals.

Done when every record carries all its fields, the report shows the three shares of voice with their answer counts and the vendorless rate, the cohort split is printed, every lost prompt has a label, every untracked brand has been added, and every gap names its prompt ids.

## Step 4. Trace the sources

AI answers lean on a small set of pages. Find them.

1. Save every cited URL in `sources.csv` with its title, domain, and the prompt ids and engines that cited it.
2. Group by domain and count the answers per domain. The top 20 domains are your map.
3. Label each page as review site, best-X roundup, Reddit, YouTube, documentation, GitHub, competitor site or own site, and as owned, earned or third-party.
4. For each top page, record its date, whether it recommends the product, mentions it or omits it, and whether its claims about the product are current and true.
5. Read the winning pages. Record the page type, the top products it ranks, what makes it citable (a comparison table, prices with a unit, a benchmark, a verdict per use case, code samples, a dated update) and the one or two sentences an answer would most likely lift. Compare it with your own page on the same question and write one line per lost prompt: who wins, and why.
6. Check the profile pages on G2, Capterra, GitHub, Product Hunt, Crunchbase and partner directories for old prices, old screenshots, missing features and dead links.
7. Read the Reddit threads and YouTube videos that surface in answers. Note what buyers praise and what they complain about.
8. Trace every wrong claim. Search for its exact text near the product name on cited pages, your own site, your profiles and old blog posts. Check competitors' comparison and alternatives pages first, because they are a common source of wrong facts about a brand. Record the source URL, or list the places you searched without a match.

For the ten prompts closest to buying, check what ranks on Google for the same words. AI Overviews and AI Mode start from Google's index, and ChatGPT's searches often pull the same pages. Say that your search tool is not Google.

Read the domain table as a to-do list. A roundup cited in 41 answers matters more than any page you could write.

Done when every cited URL is saved, each of the top 20 domains has a type, a hypothesis and a note on what makes the winning page citable, and every wrong claim has a source URL or a list of the places searched.

## Step 5. Fix technical access

If crawlers cannot read your pages, content fixes change nothing, so do this before writing content.

```bash
python scripts/site_check.py example.com --pricing /pricing --crawl 40 --out site-check.json
```

It checks robots.txt per bot and across the docs and blog hosts it finds, the CDN or firewall response to each AI crawler, text in the raw HTML, prices as plain text, schema, canonicals, `llms.txt`, sitemap dates, and up to 40 key pages for errors, `noindex` tags, bad canonicals and empty pages. Use `scripts/check_access.sh` for the log side, and for a quick look at one URL.

```bash
scripts/check_access.sh raw https://example.com /pricing 'per month|\$[0-9]+|free plan'
scripts/check_access.sh logs /var/log/nginx/access.log
```

- Read robots.txt on every host that matters: `www`, the apex, `docs.`, `blog.`, `help.` and any subdomain the answers cite. They often differ.
- Decide on purpose which bots to allow. Training bots and search bots are separate, and allowing one does not require allowing the other. Blocking a search bot means that engine cannot read the page when it answers. Blocking `Google-Extended` can also keep the site out of Gemini apps and grounding, not just training.
- A CDN can block a crawler that robots.txt allows. Test it, then confirm in the CDN's bot logs before changing anything. A user agent string from your laptop is not the crawler, and a fake Googlebot is often blocked while the real one gets in.
- Counter-evidence wins. If several engines already cite pages on the host, engines can reach it, so do not put a crawler fix at the top of the plan.
- Move pricing, plan limits and feature lists out of images, PDFs, lazy tabs and client-side JavaScript, and into server-rendered text or a table.
- Find the pages the sitemap forgets: single-page app routes, cited subdomains, and old URLs AI still cites that now return 404.
- Fix broken canonicals, redirect chains and accidental `noindex` tags, and give locale copies `hreflang` and a canonical.
- Make the title, meta description, Organization and Product schema, and `llms.txt` describe the current product. Keep one description across G2, GitHub, Crunchbase, LinkedIn and the package registry.
- Check that the pages that matter are indexed in Search Console and Bing Webmaster Tools. Copilot answers from Bing's index.

Read `references/site-readiness.md` for what each check means and the failures the script cannot see. Decide whether `llms.txt` helps by testing it, not by assuming. It helps coding agents more than chat answers.

Done when each important page returns 200 to search bots or carries a documented deliberate block, shows pricing and limits in the raw HTML, has a correct canonical, is in the sitemap or linked from one, and has passed a recheck after deployment. Important pages are pricing, features, documentation and the top landing pages.

## Step 6. Fix content and third-party sources

Every fix needs evidence from the answers or a check you ran. No evidence, no fix. That rule is the quality filter: a fix nothing points to is usually off-topic.

Start with your own site, then work outward. Read `references/content-and-actions.md` for the page types, the rules that keep a fix list honest and the review checklist.

On your own site:

- Give each high-value buyer question one page. Use the question as the heading in the buyer's words, answer it in the first two sentences, name the product in the first paragraph when it is the answer, and put details, a table and examples below. Keep the last-updated date true.
- Match the page type to the question. Pricing questions want a pricing page. Comparison questions want a vs or alternatives page with real numbers at a stated volume and a section on where the competitor is better. "Best X" questions want a ranked roundup.
- Write honest comparisons that name where each competitor wins. Readers and models trust comparisons that admit weaknesses and skip the ones that read as ads.
- Own the "alternatives to <the brand>" question too. If buyers ask AI for alternatives to you, the page that sets that comparison should be yours.
- Publish original data with the method, the raw numbers and the limits.
- Update prices, plan limits, features and integrations on the day they change. Keep docs and changelogs current.
- When AI reads your page and still picks a rival, treat it as positioning. Put what the product is, who it is for, the price and the comparison in an opener. More reference content will not fix it.
- Write one accurate company description and product summary, and use the same name, category, one-line description and founding facts everywhere. If AI confuses you with a similarly named company, find the page that causes it and add disambiguation that says what you are and what you are not.

Before a page ships, check every citation by reading it. A link that loads is not a link that supports the sentence. Cut the claim or the citation when the cited page does not say it. Do not cite a competitor as a general authority, do not cite your own product as a neutral example, and do not use headings from a template.

On third-party sites:

- For each wrong claim, fix in this order. Update your own page and redirect the old one. Update your profiles. Email the third-party pages that repeat the claim. If a site never updates, publish a plain-text page of correct facts on your domain and link to it from your profiles.
- Email the authors of roundups that AI keeps quoting. Bring something specific, such as a new feature, a benchmark or a correction to their entry, and state who you are. Send outreach only to neutral parties: publishers, list authors, directories and communities. Never pitch a company that sells a competing product. `references/templates.md` section 4 has an email.
- Join Reddit and community threads openly as someone from the company.
- Expect low reply rates, follow up once, and log every request with its date and status.

Done when every cited page about the product is true and current, every wrong third-party claim has a sent request with evidence or a correction page on your domain, every page draft has passed the review checklist, and every outreach email is logged with its date and status.

## Step 7. Prioritize

Score each gap from steps 3 to 6.

```
priority = prompts affected x intent weight / effort in days, with a minimum of 0.25 days
```

Weight 3 for best-X, X vs Y, alternatives and pricing prompts. Weight 2 for use case, evaluation and implementation prompts. Weight 1 for general problem questions. Break ties toward gaps where the product is already mentioned, because those sit closest to a recommendation. Move a gap up when analytics tie it to lost demos or signups.

Tag every action as a page edit, a new page, outreach, community or a technical fix. Name who wins the target prompts now and why. Quote at least one number from an answer or a check. Check whether a page already covers the question before proposing a new one. One deliverable per action, and no bundles.

If the product already wins a topic, the right action for that topic is nothing. An empty plan can be correct. Check that you are winning before you assume the plan is broken.

The formula gives a starting order. Adjust it when you have a reason, and write the reason down.

Tie the work to outcomes where tracking exists. Review referral traffic from AI platforms, the landing pages involved, assisted conversions, signups, trials, demos, and any lead who says an AI assistant sent them. Referral data is incomplete, so it understates AI influence.

Done when every gap has a row with its prompt count, intent weight, effort, score, action type, owner and status, the table is sorted by score, and no row lacks an evidence link.

## Step 8. Ship and rerun

1. Measure the noise floor before you change anything. Run the same set twice, a few days apart, with nothing shipped between them. Differences between those two runs are your noise floor.
2. Write each fix. That covers pages, profile updates, outreach emails, redirects and `robots.txt` changes.
3. Have a person review facts, tone and claims before anything goes out.
4. Ship, and record the deployment date and URL in a shipped log.
5. Wait a few weeks, because engines refresh at different speeds. Two to four weeks is the usual first look.
6. Rerun the identical prompt set with the same wording, surfaces, countries and settings. Keep the old runs.
7. Compare with the baseline.

```bash
python scripts/score_runs.py new_runs.jsonl --baseline old_runs.jsonl --prompts prompts.csv \
  --brand "Ledgerly=ledgerly.example" --competitor "FreeAgent=freeagent.com"
```

8. Read movement at the level it happened. Retrieval means your page became a source. Mention means the product got named. Recommendation means it was presented as a pick. First place means it won the answer. These move in that order and at different speeds, so a retrieval change with no naming change is a real result, and it points at the page's positioning rather than indexing.
9. Call a change real only when it is larger than the run-to-run swing in the baseline and holds in a second rerun. For counts out of the same denominator, check a two-proportion test before you call anything. Report anything smaller as not distinguishable from noise.
10. Tie each change to a fix. A prompt that changed and cites nothing you shipped is probably noise or a competitor's move.
11. Rerun after a major product or pricing release, a documentation restructure, a competitor launch or pricing change, a model or app update, and a change of positioning. Also rerun on a fixed schedule, such as monthly.

Report what changed, what did not and what stays uncertain. `references/templates.md` section 6 has the report format.

Done when the report compares against the baseline on identical prompts and conditions, every number carries its answer count, every change is tied to a shipped fix or marked unexplained, and every open gap carries into the next cycle.

## Before presenting results

- App, API and agent results are labelled separately.
- Every percentage has its answer count beside it.
- Category words and buyer words are reported apart, never pooled into one rate.
- Ranks below the sample threshold are shown as raw counts, not as a position.
- Collection failures and excluded runs are reported, not counted as zeros.
- Every sentence about the data has been recomputed from the raw answers, not just the tables. Watch for "only", "none", "never" and unit drift between answers, citations, URLs and prompts.
- Explanations of why a source is trusted are labelled as hypotheses.
- New competitors are marked new, with the date discovered.
- Every recommendation points to a finding, its prompt ids and an evidence link.

## Credit

The checklist this skill runs comes from jam (@spreadjam): https://x.com/spreadjam/status/2126441489412808894, posted 28 November 2026. This is an independent implementation, not affiliated with spreadjam.

The prompt cohorts, evidence rules and site checks also draw on jam's open source openaeo skill (MIT, https://github.com/wespreadjam/openaeo). `scripts/site_check.py` is adapted from it. Keep this credit in place if you adapt the skill for someone else.
