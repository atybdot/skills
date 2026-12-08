# Prompt research

The prompt set is the instrument. Every number after it is a measurement taken with it. A bad set does not give a noisy answer, it gives a confident answer to the wrong question.

## Start from the product, not from keywords

The first version of most prompt sets starts with SEO keyword research, pulls keywords, and turns each one into a question. Keyword tools expand a seed into whatever has search volume nearby, and "nearby" includes ordinary words, other products and other countries.

This works better:

1. Write down what the product actually does, as capabilities, jobs and pain points, taken from its own site and docs. One line each, with the page that shows it.
2. Group those into buyer-intent categories, one capability or intent each, distinct and non-overlapping, written the way a customer describes what they are trying to do. A narrow product has 8 to 10. A broad one has 15 to 20. Do not pad and do not collapse.
3. Write about five prompts per category, each from a different angle.
4. Use search volume only as a coverage check. If a high-volume intent has no category, add one. Never turn a keyword into a category, and never copy keyword phrasing into a prompt.

The unit of value is the set of answers to one buyer intent, not a keyword.

## Angles within a category

Five prompts that all say "best X for Y" measure one thing five times. Vary the angle:

| Angle | Example |
|---|---|
| superlative | best invoicing app for freelancers |
| use case | invoicing for a VAT-registered UK freelancer |
| feature | invoicing app that sends payment reminders automatically |
| persona | invoicing for a two-person design studio |
| budget or constraint | cheap invoicing app under $15 a month |

Every "best X" prompt gets a real constraint from the buyer's world: team size, budget, stack, industry or country. "Best CRM?" is a coin toss. "Best CRM for a 6 person agency that lives in Gmail" is a buyer.

## Two cohorts: category words and buyer words

Most buyers do not know the category's name. They describe the job: "how do I stop chasing clients who pay late", not "accounts receivable automation". A prompt set written only in the product's vocabulary measures whether the model can map the category to vendors. It does not measure discovery.

Build two discovery cohorts and report them apart, never pooled.

- **Category cohort.** The category's own words. A competitor name is allowed, at most one per prompt.
- **Buyer cohort.** The problem in the words of the person who has it, with the category's vocabulary banned.

Write the banned list down in `scope.md`: the category words, every vendor name in the category, and any phrasing that only exists in marketing. Situation nouns the asker already lives with stay allowed, such as their CRM, phone system or framework, and "an API".

Enforce the ban with a script that reads only the prompt text of buyer-cohort rows. A hand-written prompt quietly reintroduces a banned word.

```bash
python3 - <<'PY'
import csv, re
banned = re.compile(r"invoice|billing|accounts receivable|ledgerly|freshbooks|wave", re.I)
for row in csv.DictReader(open("prompts.csv")):
    if row["cohort"] == "buyer" and banned.search(row["prompt"]):
        print(row["id"], row["prompt"])
PY
```

Read the hits by hand. Some are legitimate: a competitor name in a category prompt, or a situation noun on the allow list. Fix the rest.

In published audits, the buyer cohort is often a different market. The tools that get named are general ones (a notes app, an automation tool, a spreadsheet) and the channels (GitHub, Reddit, Stack Overflow), not the category's vendors. Some buyer answers name nobody at all. Treat both as findings, and add the recurring names to the competitor list for that cohort.

Two checks before you claim anything from the buyer cohort:

- **Does the wording just summon the product?** Compare the product's rate on category prompts that happen not to use the category's key words against the rest. If the rates are the same within noise, you have a vacancy, not hidden traction. Say so.
- **Does publishing work in that space?** Measure what share of citations go to any vendor's own site in each cohort. When it is high, your own pages can win the question. When it is low, the answers are built from communities, docs and independent publishers, and a new page alone will not move them.

## Pin every prompt to a capability

Give each discovery prompt the id of the capability it asks about. After scoring, a capability whose prompts never produced an answer naming the product is unconnected. The list of unconnected capabilities, split by cohort, is a content plan. It also catches the features a category-only prompt set never asks about.

## Branded prompts are diagnostics

Prompts that name the brand ("what is X", "how much does X cost", "X vs Y") only show whether the engine knows the brand and whether what it says is true. Keep them in their own set, and exclude them from every visibility rate.

Five are enough:

- what is <brand>
- how much does <brand> cost
- does <brand> support <a feature it has>
- <brand> vs <main competitor>
- is <brand> good for <their main use case>

## Head-to-head prompts

"Competitor A vs Competitor B" prompts are real buyer questions, but they structurally shut the product out. An answer comparing two named products rarely adds a third. Cap them at a couple, or report them as their own type, and never let them drag down the headline rate unlabelled.

## Locale

Market and language belong in the prompt, not in a setting applied afterwards.

- Decide the country and language before research. Keyword tools default to a country, and the default is often wrong.
- Write prompts natively in the target language. Translated prompts read as English questions with foreign words.
- Relax any automated prompt check for languages other than English. A rule like "must start with a question word" rejects every Spanish prompt.
- Set the engine's location to the market where the app allows it, and report each country apart.

## Gates against skew

If you automate any part of prompt generation, the filters are where bias hides.

- **Vertical skew.** A hardcoded "is this a software problem?" word list rejects a company that sells ingredients, services or hardware. Decide relevance against the brand's own vocabulary: its capabilities, audience and pain points.
- **Demand contamination.** Keyword expansion pulls in terms that share a word with the seed and nothing else: "cell phone plans" for a clinic scheduling tool, "vim tools" for a machine learning library. Check every candidate against the brand profile, then read the output. If a prompt would embarrass you on the customer's dashboard, the filter is wrong.
- **Template leaks.** A fill-in template breaks on the first wrong part of speech ("for teams who want to choosing task management tools"). Check grammar on the output, or have a model write the question from the capability and the persona.

## Freeze the set

Once tracking starts, the prompt set is the baseline. Changing it breaks every comparison.

- Keep prompt ids and text byte-identical across runs.
- Add new prompts with new ids. Never renumber.
- Number prompts within their cohort (`cat-07`, `job-07`), so adding a cohort does not shift every id.
- Never recreate the set on a schedule. A weekly job that rebuilds prompts under new ids detaches every past answer from its prompt.
- Change the set deliberately, for a user edit, a new product line or a new market. Record the date, and compare old and new prompts separately.

## Checklist

- [ ] Categories come from what the product does, not from keywords.
- [ ] About five prompts per category, each a different angle, each with a real constraint.
- [ ] A buyer cohort with the category vocabulary banned by a script.
- [ ] Every discovery prompt pinned to a capability, and every capability covered.
- [ ] Branded prompts in their own set, excluded from visibility.
- [ ] Head-to-heads capped or reported apart.
- [ ] Country and language fixed before research; prompts written natively.
- [ ] Every prompt read by a person once. Off-topic prompts deleted, not tolerated.
- [ ] Ids and text frozen.
