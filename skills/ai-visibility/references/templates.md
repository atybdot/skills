# Templates

Ledgerly is a made-up invoicing app for freelancers. Every example below is a pattern. Replace the names and numbers with real ones, and do not reuse the figures as data.

Sections 1 and 2 serve steps 1 and 4. Sections 3 and 4 serve step 6. Sections 5 and 6 serve steps 7 and 8.

## 1. Prompt set, step 1

One row per prompt. Keep the file stable across reruns.

```csv
id,prompt,type,persona,budget,country,language,use_case,source,collected,branded
1,best invoicing app for freelancers,best-x,freelancer,any,US,en,invoicing,sales-call-014,2026-11-02,no
2,best invoicing app for a UK freelancer who is VAT registered,best-x,freelancer,any,UK,en,vat-invoicing,reddit-r-UKFreelancers,2026-11-03,no
3,cheap invoicing tool under $15 a month,best-x,freelancer,low,US,en,invoicing,support-ticket-882,2026-11-05,no
4,freshbooks vs wave for a one person business,x-vs-y,freelancer,low,US,en,invoicing,g2-review,2026-11-05,no
5,alternatives to freshbooks,alternatives,freelancer,any,US,en,invoicing,sales-call-021,2026-11-06,no
6,how do I stop chasing clients who pay late,problem,freelancer,any,US,en,late-payment,reddit-r-freelance,2026-11-07,no
7,how much does ledgerly cost,pricing,any,any,US,en,pricing,brand-check,2026-11-08,yes
8,does ledgerly have a free plan,pricing,any,any,US,en,pricing,brand-check,2026-11-08,yes
9,ledgerly vs freshbooks,x-vs-y,freelancer,any,US,en,invoicing,brand-check,2026-11-08,yes
```

The jargon test uses paired rows. Label the rewritten row in the source column.

| Industry phrasing | Buyer phrasing |
|---|---|
| accounts receivable automation platform | app that chases clients who haven't paid me |
| headless CMS | CMS where developers can build the site however they want |
| SOC 2 compliance tooling | how do I pass a security review for my startup |

## 2. Source table, step 4

Group cited URLs by domain, count the answers, and read the table from the top.

| Domain | Cited in | Type | You listed? | Note |
|---|---|---|---|---|
| example-review.com/best-invoicing-apps | 41 answers | roundup | no | Lists Ledgerly at the 2024 price |
| reddit.com/r/freelance | 29 answers | forum | rarely | Buyers praise a competitor's support |
| g2.com | 24 answers | review site | yes, outdated | Profile shows the old price |
| competitor.com/blog/invoicing-guide | 18 answers | competitor blog | n/a | Opens with a direct answer and a table |
| youtube.com | 11 answers | video | no | Two reviews of competitors |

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

Log each email in the action table with its date, the site, the exact claim and the reply status.

## 5. Action table, step 7

```markdown
| Gap | Prompts | Intent weight | Effort | Score | Owner | Status |
|---|---|---|---|---|---|---|
| Pricing missing from raw HTML | 18 | 3 | 0.25 day | 216 | Dev | shipped 2026-12-01 |
| Outdated G2 profile | 24 | 2 | 0.25 day | 192 | Priya | open |
| Missing from the top "best invoicing apps" roundup | 41 | 3 | 1 day | 123 | Priya | email sent 2026-12-02 |
| No page for UK VAT questions | 12 | 3 | 3 days | 12 | Sam | open |
| No YouTube presence | 11 | 1 | 15 days | 0.7 | none | later |
```

Score is prompts times intent weight divided by effort in days. The table is sorted by score. When you move a row against its score, write the reason in the status column.

## 6. Report, step 8

Every number carries its answer count. Copy the figures from the scorer output.

```markdown
## AI visibility report, 28 November 2026

Prompts run: 240, with 180 discovery and 60 branded.
Engines: ChatGPT, Claude, Gemini, Perplexity, Google AI.
Surfaces: app and API, labelled separately.
Countries: US, UK, India.
Answers scored: the discovery count and the branded count from the scorer output.

| Metric | Baseline | This run | Change |
|---|---|---|---|
| Mention share of voice | 13.0% | 17.0% | +4.0 pts |
| Citation share of voice | 5.0% | 9.0% | +4.0 pts |
| Recommendation share of voice | 3.0% | 4.0% | +1.0 pt |
| Wrong branded claims | 14 | 6 | -8 |

Run-to-run swing in the baseline: 12 of 90 repeat cells were unstable.

What changed. The pricing page now renders in raw HTML. ChatGPT stopped quoting the old $29 price in the US.

What did not. Perplexity still cites the 2024 G2 listing. The G2 update is pending.

Uncertain. The mention gain is 4 points, and the baseline swing is close to that size. A second rerun will settle it.

Next. Outreach to the three roundup authors. The UK VAT page.
```
