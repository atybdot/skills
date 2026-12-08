# Templates

Ledgerly is a made-up invoicing app for freelancers. Every example below is a pattern. Replace the names and numbers with real ones, and do not reuse the figures as data.

Sections 1 and 2 serve steps 1 and 4. Sections 3 and 4 serve step 6. Sections 5 to 8 serve steps 7 and 8.

## 1. Prompt set, step 1

One row per prompt. Keep ids and text stable across reruns. `cohort` is `category`, `buyer` or `branded`. `capability` links the prompt to `scope.md`.

```csv
id,cohort,prompt,type,capability,persona,budget,country,language,use_case,source,collected,branded
cat-01,category,best invoicing app for freelancers,best,cap-01,freelancer,any,US,en,invoicing,sales-call-014,2026-11-02,no
cat-02,category,best invoicing app for a UK freelancer who is VAT registered,best,cap-02,freelancer,any,UK,en,vat-invoicing,reddit-r-UKFreelancers,2026-11-03,no
job-01,buyer,how do I stop chasing clients who pay late,howto,cap-03,freelancer,any,US,en,late-payment,reddit-r-freelance,2026-11-07,no
job-02,buyer,cheap way to invoice a client from my phone,price,cap-01,freelancer,low,US,en,invoicing,support-ticket-882,2026-11-05,no
cat-03,category,freshbooks vs wave for a one person business,vs,cap-01,freelancer,low,US,en,invoicing,g2-review,2026-11-05,no
cat-04,category,alternatives to freshbooks,alternatives,cap-01,freelancer,any,US,en,invoicing,sales-call-021,2026-11-06,no
b-01,branded,how much does ledgerly cost,branded,cap-04,any,any,US,en,pricing,brand-check,2026-11-08,yes
b-02,branded,does ledgerly have a free plan,branded,cap-04,any,any,US,en,pricing,brand-check,2026-11-08,yes
```

After writing the set, check the buyer cohort against the banned list. Paste the script output into `scope.md` so the check is visible.

```bash
python3 - <<'PY'
import csv, re
banned = re.compile(r"invoic|bill|receivable|ledgerly|freshbooks|wave", re.I)
for row in csv.DictReader(open("prompts.csv")):
    if row["cohort"] == "buyer" and banned.search(row["prompt"]):
        print(row["id"], row["prompt"])
PY
```

Read the hits. A competitor name in a category prompt is fine. A category word in a buyer prompt is not.

## 2. Source table, step 4

Group cited URLs by domain, count the answers, and read the table from the top.

| Domain | Cited in | Type | You listed? | Note |
|---|---|---|---|---|
| example-review.com/best-invoicing-apps | 41 answers | roundup | no | Lists Ledgerly at the 2024 price |
| reddit.com/r/freelance | 29 answers | forum | rarely | Buyers praise a competitor's support |
| g2.com | 24 answers | review site | yes, outdated | Profile shows the old price |
| competitor.com/blog/invoicing-guide | 18 answers | competitor blog | n/a | Opens with a direct answer and a table |
| youtube.com | 11 answers | video | no | Two reviews of competitors |

For the top pages, add what makes the winner citable, which is what the fix has to match.

| Page | Type | Ranks you | What makes it citable | Statement an answer would lift |
|---|---|---|---|---|
| example-review.com/best-invoicing-apps | roundup | no | price table per month, verdict per persona | "Ledgerly is the cheapest option for a solo freelancer" |
| competitor.com/blog/invoicing-guide | vendor guide | n/a | direct answer in the first sentence, dated | "Xero is better once you need payroll" |

## 3. Buyer-question page, step 6

The prompt is "best invoicing app for a UK freelancer who is VAT registered". The page puts the answer first, admits a weakness and carries a true date.

```markdown
# Best invoicing app for a VAT-registered UK freelancer

Ledgerly handles VAT on every invoice and exports the figures HMRC's
Making Tax Digital rules ask for. It costs 12 pounds a month. FreeAgent
and Xero are stronger if you also need payroll.

Last updated 28 November 2026.

| | Ledgerly | FreeAgent | Xero |
|---|---|---|---|
| Price per month | 12 | 19 | 15 |
| VAT returns | yes | yes | yes |
| Payroll | no | yes | yes |
| Free plan | yes, 5 clients | no | no |
```

The line saying Ledgerly has no payroll makes the rest of the page more believable.

## 4. Outreach email, step 6

State who you are, quote the exact claim, give evidence and links, and offer access. Ask for the correction and nothing else.

```
Subject: Ledgerly's free plan changed in March, your list shows the old one

Hi Sam,

I work at Ledgerly. Your "Best invoicing apps for freelancers" post lists
Ledgerly at $29 a month with no free plan. Since March we have a free plan
for up to 5 clients, and the paid plan is $12.

Pricing page: https://ledgerly.example/pricing
Changelog entry: https://ledgerly.example/changelog/free-plan

I can give you a test account if you want to check anything.

Priya
```

Log each email with its date, the site, the exact claim and the reply status.

## 5. Action card, step 7

One card per action. If a field cannot be filled from evidence, the action is not ready.

```markdown
**Title:** Publish a "Ledgerly vs FreeAgent" page with a per-month price table
**Type:** new page
**Gap:** own page read, rival won
**Impact:** high, 9 buying prompts
**Why:** FreeAgent is the first pick in 9 of 12 answers to "Ledgerly vs FreeAgent" and the 4 alternatives prompts.
**Who wins now, and why:** FreeAgent's own comparison page answers the question in its first line and compares at 10 clients. We have only a general homepage.
**Evidence:**
- p04, p07, p11: answers cite competitor.com/compare/ledgerly, FreeAgent first
- sources.csv: competitor.com cited in 6 answers, ledgerly.example in 0
**Target prompts:** p04 "alternatives to freshbooks", p07 "ledgerly vs freeagent", p11 "best invoicing app for a two person studio"
**Our current facts it needs:** price 12/month, free plan 5 clients, no payroll (pricing page, 2026-11-28)
**Existing pages checked:** /compare/ is a stub with no table, /pricing has no comparison
**Deliverable:** one comparison page with a table at 1, 10 and 50 clients, and a section on when FreeAgent is the better pick
**Shipped:** 2026-12-02, https://ledgerly.example/compare/freeagent
**Rerun result:** 2026-12-20, retrieval on 3 prompts, no change in naming yet
```

## 6. Priority table, step 7

```markdown
| Gap | Prompts | Intent weight | Effort | Score | Type | Evidence | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| Pricing missing from raw HTML | 18 | 3 | 0.25 day | 216 | technical | site-check.json | Dev | shipped 2026-12-01 |
| Outdated G2 profile | 24 | 2 | 0.25 day | 192 | outreach | sources.csv, G2 row | Priya | open |
| Missing from the top "best invoicing apps" roundup | 41 | 3 | 1 day | 123 | outreach | sources.csv | Priya | emailed 2026-12-02 |
| No page for UK VAT questions | 12 | 3 | 3 days | 12 | new page | p21 to p32 | Sam | open |
| No YouTube presence | 11 | 1 | 15 days | 0.7 | community | p40 to p50 | none | later |
```

Score is prompts times intent weight divided by effort in days. The table is sorted by score. When you move a row against its score, write the reason in the status column.

## 7. Shipped log, step 8

One row per fix that went live. The rerun reads this to tie a change to a fix.

```markdown
| Date | Fix | URL | Prompts it should move | Rerun result |
|---|---|---|---|---|
| 2026-12-01 | Pricing in raw HTML | /pricing | p01, p03, p09 | 2026-12-20: retrieval on 3, no naming change |
| 2026-12-02 | Ledgerly vs FreeAgent page | /compare/freeagent | p04, p07, p11 | pending |
```

## 8. Report, step 8

Every number carries its answer count. Copy the figures from the scorer output.

```markdown
## AI visibility report, 28 November 2026

Prompts run: 240, with 180 discovery and 60 branded.
Discovery split: 90 category words, 90 buyer words.
Engines: ChatGPT, Claude, Gemini, Perplexity, Copilot, Google AI.
Surfaces: app and API, labelled separately.
Countries: US, UK, India.
Answers scored: the discovery count and the branded count from the scorer output.
Collection failures: 4, all rerun before scoring.

| Metric | Baseline | This run | Change |
|---|---|---|---|
| Mention share of voice | 13.0% (117/900) | 17.0% (153/900) | +4.0 pts |
| Citation share of voice | 5.0% (45/900) | 9.0% (81/900) | +4.0 pts |
| Recommendation share of voice | 3.0% (27/900) | 4.0% (36/900) | +1.0 pt |
| Answers recommending you | 2.0% (18/900) | 3.0% (27/900) | +1.0 pt |
| Vendorless answers | 41.0% (369/900) | 39.0% (351/900) | -2.0 pts |
| Wrong branded claims | 14 | 6 | -8 |

Category words: recommended in 6.7% (6/90). Buyer words: recommended in 0% (0/90).
Run-to-run swing in the baseline noise pair: 12 of 90 repeat cells were unstable.

What changed. The pricing page now renders in raw HTML. ChatGPT stopped quoting the old $29 price in the US. The Ledgerly vs FreeAgent page was cited in 3 answers, so retrieval moved, not naming.

What did not. Perplexity still cites the 2024 G2 listing. The G2 update is pending. No buyer-words answer named a vendor yet.

Uncertain. The mention gain is 4 points, and the baseline swing is close to that size. A second rerun will settle it.

Next. Outreach to the three roundup authors. The UK VAT page for the buyer-words cohort.
```
