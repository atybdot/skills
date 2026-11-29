---
name: ai-visibility
description: Measure what ChatGPT, Claude, Gemini, Perplexity and Google AI say about a product, trace each wrong or missing answer to the page behind it, fix those pages, and rerun the same questions. Use whenever the user mentions AEO, GEO, LLM SEO, AI search visibility, AI share of voice, getting recommended by AI, AI citations, AI referral traffic, AI quoting a wrong price or feature, or asks why AI does not mention their brand, even if they use none of those terms. Also use when a developer tool owner wants coding agents such as Claude Code or Cursor to recommend their tool and install it correctly.
---

# AI visibility

Buyers now ask AI assistants before they search Google. A wrong or missing answer costs customers, and no ranking report shows it. This skill finds out what the assistants say, traces each answer to the pages behind it, fixes those pages, and reruns the same questions to see what moved.

The work is a loop. Models update, competitors publish and answers drift, so plan the rerun before the first fix.

## Terms

Later steps use these words without redefining them.

- **Discovery prompt.** A question that does not name the product, such as "best invoicing app for freelancers". It measures whether buyers who have never heard of the product hear about it.
- **Branded prompt.** A question that names the product or company. It measures whether what AI says about the product is true. Branded prompts never count toward discovery scores, because a buyer who types your name already knows you.
- **Surface.** How an answer was produced. App is the real consumer product a buyer uses. API is a model called directly. Agent is a coding agent such as Claude Code or Cursor. Apps add search, memory and system prompts that the API lacks, so surfaces answer differently. Label every run with its surface, and trust the app when surfaces disagree.
- **Cell.** One prompt on one engine, one surface and one country.
- **Run.** One answer from one cell. A run is a sample. A single run is never a result.
- **Mention.** The product name appears in the answer.
- **Citation.** The answer links a page on the product's own domain.
- **Recommendation.** The answer actively suggests the product as a good choice. A model can mention you and still send the buyer to a competitor, so score the three signals separately and never merge them into one number.
- **Share of voice.** The product's count divided by the count for every product in the same set of answers. Report it three times, once for mentions, once for citations and once for recommendations. Print the denominator and the answer count beside every figure. `scripts/score_runs.py` applies the counting rules.
- **Gap.** A finding backed by evidence. The product is absent, mentioned but not recommended, recommended for the wrong use case, or described wrongly.

## Working rules

- Keep the evidence. Save every prompt, full answer, cited URL, date, engine, surface and country. Store raw answers apart from scores, so a change in scoring never forces new runs.
- Separate what you observed from what you assumed. A missing input becomes a written assumption.
- Report the scope you tested. Name the engines, countries and personas that were actually run. Leave untested ones out of every claim.
- Treat explanations as hypotheses. "AI trusts this page because it has original data" stays a hypothesis until a test supports it.
- Read share of voice as visibility in answers. It does not measure market share or customer preference.
- Win with accurate, useful pages. Publish true and current facts, honest comparisons and benchmarks that show their method. Send outreach under your real identity and state your affiliation. Fake reviews, hidden text, invented benchmarks and astroturfed threads put the brand at risk, because models and moderators catch them.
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

- Product name, one-line description and official domains.
- Category and the jobs buyers hire it for.
- Current pricing and plan limits.
- Three to eight known competitors.
- Target countries and languages.
- Buyer personas, company sizes and budgets.
- Platforms to test and the baseline date.
- The business outcome to move, such as qualified visits, signups, trials or demos.

Ask the user for anything that blocks work. Write every other gap into the file as an assumption and continue.

If the product is an SDK, API, CLI, framework, package, database or other developer tool, read `references/devtool-track.md` now and run it alongside steps 2 to 8. Coding agents pick tools and write install commands, so one stale line in the docs can lose an install.

Done when `scope.md` exists, every field is filled or marked assumed, and the capability check names what each missing tool limits.

## Step 1. Build the prompt set

Buyers type full sentences into AI assistants, in their own words, and those words differ from your category name. Collect questions in this order.

1. Sales calls, win and loss notes, demo notes.
2. Support tickets, onboarding emails, customer interviews.
3. Reddit, Hacker News, Slack and Discord communities, GitHub discussions, YouTube comments, G2 and Capterra reviews.
4. Autocomplete and People also ask, as supporting evidence only.
5. Your own extensions from use cases and competitor categories.

Rewrite each source as a natural question that keeps the buyer's intent.

Cover these question types.

- Best X for Y.
- X vs Y.
- Alternatives to X.
- Pricing and whether X is worth it.
- Use case, meaning a specific workflow, team, stack or constraint.
- Problem with no product named, such as "how do I stop chasing late invoices".
- Evaluation of security, reliability, integrations, migration and support.
- Implementation, meaning setup, compatibility, limits and time to value.

Test industry jargon against buyer language. For each category term, write the industry phrasing and the phrasing buyers use in your sources, label the rewritten one, and run both. Keep the version that matches how buyers write in the sources. Keep both when the answers differ. The number of answers that mention your category is a signal about the model, so let the buyer's wording decide.

Tag every prompt with id, text, type, persona, budget, country, language, use case, source with collection date, and branded yes or no. Keep branded and discovery prompts in separate sets. `references/templates.md` section 1 has the CSV layout.

Start with a pilot of about 40 prompts that differ in intent. Run the pilot through step 2, read the answers, repair the set, then expand to hundreds if budget and tooling allow. Near-duplicate prompts raise the count without adding information. Keep prompt wording identical in every rerun, because changed wording makes runs incomparable.

Done when `prompts.csv` holds every prompt with every tag filled, the discovery set covers every question type above, the branded set covers price, plans, features, integrations, company identity and confusion with similarly named products, and no two prompts share an intent.

## Step 2. Run the prompts

Build the matrix from every prompt, the engines ChatGPT, Claude, Gemini, Perplexity and Google AI Overviews or AI Mode, every surface available, and every target country.

- Run each discovery cell at least 3 times. When the budget is short, cut prompts and keep the 3 runs.
- Run each branded cell once, then rerun any cell that shows a wrong claim, to confirm the claim repeats.
- Keep retries apart from first results. An unfavorable answer stays in the data.
- Save the exact prompt, the full answer, engine, model or version when visible, surface, country, language, date, run index, test conditions such as logged in or out, each cited URL with its title, and every error or failed run. Leave credentials out.

Record each run as one line of `runs.jsonl`. Fill the identity fields now and the scored fields in step 3.

```json
{"run_id": "r2", "prompt_id": 2, "branded": false, "engine": "chatgpt", "surface": "app",
 "country": "UK", "run_date": "2026-11-28", "run_index": 1,
 "mentioned_brands": ["FreeAgent", "Xero", "Ledgerly"], "recommended_brands": ["FreeAgent"],
 "cited_urls": ["https://example-review.com/best-uk-invoicing"],
 "position": 3, "list_size": 3,
 "claims": [{"field": "price", "text": "from $29/month", "correct": false}]}
```

`mentioned_brands` lists brands in the order they appear. `position` is the tracked product's rank in the answer, null when absent. `claims` holds every price, feature, limit or integration claim about the product, checked against `scope.md`. The required fields are listed at the top of `scripts/score_runs.py`.

Done when every cell holds 3 saved runs or a logged failure with its reason, the raw answers are saved, and `runs.jsonl` holds one record per run.

## Step 3. Score the runs

Read each saved answer and fill the scored fields of its record. Those are `mentioned_brands`, `recommended_brands`, `position`, `list_size`, `cited_urls` and `claims`. Note the use case or persona the answer ties the product to, and the sentiment, when either changes what you would fix.

Run the scorer.

```bash
python scripts/score_runs.py runs.jsonl --brand "Ledgerly=ledgerly.example" \
  --competitor "FreeAgent=freeagent.com" --competitor "Xero=xero.com"
```

It prints the three shares of voice with their denominators, a breakdown by engine and surface, and the findings below. Add `--by country` to split by country. Read the output and list each of these as a gap, with prompt ids.

- Competitors are recommended and the product is absent.
- The product is mentioned and not recommended. The assistant knows you and does not trust you, which needs a different fix from being unknown.
- Nobody is recommended, or the answer hedges with "it depends". Nobody owns these answers yet, so they are the cheapest to win.
- The product is recommended for the wrong use case.
- A cell is unstable. Report it as unstable.
- Results differ across engines, countries or personas.
- A brand appears that is not on the tracked list. Add it to the competitor list with the date discovered, then rerun the scorer. Include these brands in every denominator.

For branded runs, list every wrong claim with its prompt, engine, surface, the wrong claim and the right fact. Look for wrong prices, invented features, old plan names, wrong integrations and confusion with a similarly named company.

A position of 5 in a list of 5 is barely a mention. Read the mean position with that in mind.

Done when every record carries all its fields, the report shows the three shares of voice with their answer counts, every untracked brand has been added, and every gap names its prompt ids.

## Step 4. Trace the sources

AI answers lean on a small set of pages. Find them.

1. Save every cited URL in `sources.csv` with its title, domain, and the prompt ids and engines that cited it.
2. Group by domain and count the answers per domain. The top 20 domains are your map.
3. Label each page as review site, best-X roundup, Reddit, YouTube, documentation, GitHub, competitor site or own site, and as owned, earned or third-party.
4. For each top page, record its date, whether it recommends the product, mentions it or omits it, and whether its claims about the product are current and true.
5. Write a hypothesis for why AI uses it. Candidates are original data, a direct answer near the top, clear structure, a recent update, named authorship and strong backlinks. Compare it with your own page on the same question.
6. Check the profile pages on G2, Capterra, GitHub, Product Hunt, Crunchbase and partner directories for old prices, old screenshots, missing features and dead links.
7. Read the Reddit threads and YouTube videos that surface in answers. Note what buyers praise and what they complain about.
8. Trace every wrong claim. Search for its exact text near the product name on cited pages, your own site, your profiles and old blog posts. Record the source URL, or list the places you searched without a match.

Read the domain table as a to-do list. A roundup cited in 41 answers matters more than any page you could write.

Done when every cited URL is saved, each of the top 20 domains has a type and a hypothesis, and every wrong claim has a source URL or a list of the places searched.

## Step 5. Fix technical access

If crawlers cannot read your pages, content fixes change nothing, so do this before writing content. Use `scripts/check_access.sh`.

```bash
scripts/check_access.sh access https://example.com / /pricing /docs
scripts/check_access.sh raw https://example.com /pricing 'per month|\$[0-9]+|free plan'
scripts/check_access.sh logs /var/log/nginx/access.log
```

- `access` shows the status each AI bot receives next to a normal browser, and the AI bot rules in `robots.txt`. CDN and bot protection such as Cloudflare can block AI bots by default.
- `raw` checks whether a fact appears in the visible text of the raw HTML. Many AI crawlers do not run JavaScript, so a price that only a script writes is invisible to them.
- `logs` shows which bots visit, which pages they request and which requests fail. If your best pages never get visited, find out why.

Decide on purpose which bots to allow. Training bots and search bots are separate, and allowing one does not require allowing the other. Review security, bandwidth and licensing before opening access. A user agent string does not prove identity, so verify bot traffic against the vendor's published IP ranges or reverse DNS. Bot names change, so read each vendor's current crawler documentation. Some robots.txt tokens, such as Google-Extended, have no crawler of their own, so inspect them in `robots.txt` only.

Fix these.

- Crawl blocks in `robots.txt`, the CDN or the firewall.
- Pricing, plan limits and feature lists that live in images, PDFs, lazy tabs or client-side JavaScript. Move them into server-rendered HTML text or a table.
- Broken canonicals, redirect chains and accidental `noindex` tags.
- Dead URLs that AI still cites. Redirect each to the current page.
- Missing or stale sitemaps.
- Weak titles, headings and internal links on important pages, and structured data where it fits.

Done when each important page returns 200 to search bots or carries a documented deliberate block, shows pricing and limits in the raw HTML, has a correct canonical, and has passed a recheck after deployment. Important pages are pricing, features, documentation and the top landing pages.

## Step 6. Fix content and third-party sources

Start with your own site, then work outward.

On your own site:

- Give each high-value buyer question one page. Use the question as the heading in the buyer's words, answer it in the first two sentences, put details, a table and examples below, and keep a last-updated date true. `references/templates.md` section 3 has a worked page.
- Write honest comparisons that name where each competitor wins. Readers and models trust comparisons that admit weaknesses and skip the ones that read as ads.
- Publish original data with the method, the raw numbers and the limits.
- Update prices, plan limits, features and integrations on the day they change. Keep docs and changelogs current.
- Rewrite pages that AI cites without recommending you. Read the page as the model would. Common causes are a page that describes the problem and never says your product solves it, a stale page, an answer buried under an intro, and a competitor page that states a clearer claim. Put the answer and your product's fit first.
- Write one accurate company description and product summary, and use the same name, category, one-line description and founding facts everywhere. Wording may differ by platform. If AI confuses you with a similarly named company, find the page that causes it and add disambiguation that says what you are and what you are not.
- Answer one real buyer question per page, with facts a reader can verify. Pages made only to match prompt variants add nothing.

On third-party sites:

- For each wrong claim, fix in this order. Update your own page and redirect the old one. Update your profiles. Email the third-party pages that repeat the claim. If a site never updates, publish a plain-text page of correct facts on your domain and link to it from your profiles.
- Email the authors of roundups that AI keeps quoting. Bring something specific, such as a new feature, a benchmark or a correction to their entry, and state who you are. `references/templates.md` section 4 has an email. Expect low reply rates, follow up once, and log every reply.
- Join Reddit and community threads openly as someone from the company.

Done when every cited page about the product is true and current, every wrong third-party claim has a sent request with evidence or a correction page on your domain, and every outreach email is logged with its date and status.

## Step 7. Prioritize

Score each gap from steps 3 to 6.

```
priority = prompts affected x intent weight / effort in days, with a minimum of 0.25 days
```

Weight 3 for best-X, X vs Y, alternatives and pricing prompts. Weight 2 for use case, evaluation and implementation prompts. Weight 1 for general problem questions. Break ties toward gaps where the product is already mentioned, because those sit closest to a recommendation. Move a gap up when analytics tie it to lost demos or signups.

The formula gives a starting order. Adjust it when you have a reason, and write the reason down.

Tie the work to outcomes where tracking exists. Review referral traffic from AI platforms, the landing pages involved, assisted conversions, signups, trials, demos, and any lead who says an AI assistant sent them. Referral data is incomplete, so it understates AI influence.

Done when every gap has a row with its prompt count, intent weight, effort, score, owner and status, and the table is sorted by score. `references/templates.md` section 5 has the layout.

## Step 8. Ship and rerun

1. Write each fix. That covers pages, profile updates, outreach emails, redirects and `robots.txt` changes.
2. Have a person review facts, tone and claims before anything goes out.
3. Ship, and record the deployment date in the action table.
4. Wait a few weeks, because engines refresh at different speeds.
5. Rerun the identical prompt set with the same wording, surfaces, countries and settings. Keep the old runs.
6. Compare with the baseline.

```bash
python scripts/score_runs.py new_runs.jsonl --baseline old_runs.jsonl \
  --brand "Ledgerly=ledgerly.example" --competitor "FreeAgent=freeagent.com"
```

7. Call a change real only when it is larger than the run-to-run swing in the baseline, which the scorer prints, and holds in a second rerun. Report anything smaller as not distinguishable from noise.
8. Rerun after a major product or pricing release, a documentation restructure, a competitor launch or pricing change, a model or app update, and a change of positioning. Also rerun on a fixed schedule, such as monthly.

Report what changed, what did not and what stays uncertain. `references/templates.md` section 6 has the report format.

Done when the report compares against the baseline on identical prompts and conditions, every number carries its answer count, and every open gap carries into the next cycle.

## Before presenting results

- App, API and agent results are labelled separately.
- Every percentage has its answer count beside it.
- Explanations of why a source is trusted are labelled as hypotheses.
- New competitors are marked new, with the date discovered.
- Failed runs and missing data are reported.
- Every recommendation points to a finding and its prompt ids.

## Credit

The checklist this skill runs comes from jam (@spreadjam): https://x.com/spreadjam/status/2126441489412808894, posted 28 November 2026. This is an independent implementation, not affiliated with spreadjam. Keep this credit in place if you adapt the skill for someone else.
