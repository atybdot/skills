# Scoring

Turning a folder of answers into numbers that mean something.

## Mention, recommendation, citation

Three different things. Track all three and never let one stand in for another.

| Signal | Meaning | Why it is separate |
|---|---|---|
| Mention | the answer names the brand | can be a warning, a passing note or a list of what exists |
| Recommendation | the answer presents the brand as a good choice the reader could pick | this is what wins the customer |
| Citation | the answer links one of the brand's own URLs | engines cite pages for facts and still recommend someone else |

A recommendation is a list entry, a "use X", or a comparison row offered as a choice. These are not recommendations: a passing mention, a vendor credited as a data source, a vendor named as a counterexample, a vendor that appears only inside a cited link. In an "alternatives to X" answer, X is not recommended, even when it is named first.

## Labelling recommendations

A script can find a name. It cannot tell a recommendation from a warning. So:

1. Find candidate names by reading the answers, or with a small script that matches the tracked names. Strip URLs and inline citation labels before matching, or `utm_source=openai` becomes a mention of OpenAI.
2. Read each answer and fill `recommended_brands` in order. Do not fill it from a summariser. A summary once dropped two words from a quote and reversed its meaning.
3. Recompute position and the recommended flag from that ordered list, not from a separate label.

Skip the labelling pass for answers that name no tracked vendor. They are vendorless by definition.

## Brand detection traps

Name matching is where silent errors come from.

- **Names inside URLs.** ChatGPT links can carry `utm_source=openai`. A case-insensitive match for "OpenAI" then fires on nearly every ChatGPT answer. Strip URLs and inline labels before matching names, and match short ordinary words with exact casing.
- **Inline citation labels.** Some engines print the source domain as link text, "(linkedin.com)". Decide whether that counts as a mention, and apply the same rule on every run.
- **Accents and boundaries.** A simple word boundary treats accented letters as separators, so "áudio" matches a brand called Udio. Use exact casing for short names or a Unicode-aware boundary.
- **Names that are ordinary words.** Linear, Make, Guru, Freedom, Alfred, Granola. Each needs a context gate: words that must or must not appear nearby. Then read every match the gate accepted and every raw match it rejected, with 70 characters either side.
- **Same name, different company.** Keep a list of the other product's name, domain and phrases that only describe it. Mask its domain first. Count a mention only in sentences that do not name the other product.
- **Your own products as competitors.** If the product line has separate names, none belongs on the competitor list. Mention rates are wrong until you check.

For every gate, run both directions at least once. A gate that only ever accepts is not a gate.

## Position

Report where the product sits, not just whether it appears. Being 7th of 8 is barely there.

For citation weighting, a simple rank quality works:

```
rank_quality(position) = 1.0 at position 1
                        minus 0.1 per position down to 0.1 at position 10
                        0.05 below that
contribution          = rank_quality(position) when the brand's domain is in the source list, else 0
visibility score      = sum of contributions / eligible answers x 100
```

Compute it the same way for the product and every competitor, over the same answers, so the scores compare like with like.

## The numbers to report

Over discovery prompts only, never branded:

- Recommended rate: answers recommending the brand divided by all answers.
- First place: answers where the brand is the first recommended.
- Mention rate: answers naming the brand divided by all answers.
- Citation rate: answers citing the brand's own domain divided by all answers.
- Share of voice: the brand's recommendations divided by all recommendations in the labelled lists, for every brand.
- Vendorless rate: answers that recommend nobody divided by all answers.

Split every one by engine, by cohort, by prompt type and by capability. A pooled number hides the finding.

## Why you lost each question

Give every discovery prompt where the brand was not recommended exactly one label.

| Label | What the answer shows | Usual fix |
|---|---|---|
| Open ground | recommends no vendor at all | publish the clearest answer to that exact question, nobody owns it yet |
| Not in the running | does not name or cite the brand | get onto the pages it cites, or build the page type it cites |
| Cited, not picked | cites the brand's site, recommends others | fix the cited page: who it is for, pricing, a comparison, proof |
| Named, not picked | names the brand, recommends others | find the reason it gives, such as price, missing feature or "for enterprise", and answer it on the site and in third-party sources |
| Wrong facts | describes the brand incorrectly | fix the source page it cites |

The biggest label is usually the first thing to fix. A brand that is named and not picked needs a different repair from one that is unknown.

## Vacancy is the asset

A high vendorless rate is not a failure. It is a question nobody has claimed. Rank prompts or jobs by vendorless rate and that is your content order. In one consumer audit, 89% of answers named no product at all, and the vacancy was the headline, not the rank.

## When a rank is worth headlining

A rank like "#4 of 12" from a handful of answers is a coin flip. Before showing a rank as a headline:

- at least 30 answers behind it
- at least 3 answers citing the brand
- the brand's citation share at least 3%
- cited on at least 2 engines

Below that, show raw counts and write "too few answers to rank".

## Searched or from memory

An answer with links probably searched the web. One without probably came from what the model already knew. Tag each run with `searched` and split the results. Searched answers move with pages and third-party lists. Answers from memory move slowly, through how widely and consistently the brand is described across the web. They need different fixes.

## Competitor discovery

The competitors a founder lists are rarely the ones AI recommends instead. The tracked list decides share of voice, so build it from the answers.

1. Seed with 3 to 6 names from the site's comparison pages, a search for "<category> alternatives", and the user.
2. Collect the answers, then mine recurring capitalized names. Ignore names in fewer than 3 answers.
3. Classify each name as an owned product, a competitor, an adjacent product, or a different company with the same name. Skip people, places, publications and generic words.
4. Write match terms specific enough not to fire on ordinary words. "Brave Search", not "Brave".
5. Corroborate before admitting a name: its own domain appears next to it, or it recurs across several distinct answers. A single mention in prose with no link is often a hallucination.
6. Resolve the domain from cited sources, not by guessing the suffix. Country domains, `.io` and `.ai` break guesses often.
7. Rescan the stored answers. No new collection is needed.

Competitors added later get lost. After adding one, check it has at least one match in the stored answers, or a written reason it has none.

## Honesty

- With one run per prompt, say "one sample per prompt" next to every number.
- Do not compare two runs collected differently: different engines, logged in or out, different country, changed collector.
- Quote counts with their denominator: "6 of 360", not "1.7%" alone.
- Every sentence about the data gets checked against the data. See the section below.

## Sentences are where reports go wrong

Numbers get checked. Prose does not.

- For every sentence that makes a claim about the data (counts, "only", "none", "never", ordering, comparisons), recompute it from the raw answers.
- Watch for unit drift: answers, citations, URLs and prompts are four different denominators.
- A true statement you have no basis to make is still a defect. A pooled rate from data that cannot support pooling is one.
- Do not put your inference in the mouth of the source. Write "our reading" when it is yours.
- A count of what a detector found is a floor, not a population. If you do not know its recall, you do not know the total.
- A gap is not an opportunity until it qualifies. Before planning 40 pages for 40 prompts, take 5, check each is a real buyer question you could win, and multiply the hit rate.
- A collection failure marked as 0 quietly becomes a failing value. Check how every source reports unknowns.
