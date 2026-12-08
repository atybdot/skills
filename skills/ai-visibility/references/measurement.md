# Measurement

Visibility without signups is a chart, not a channel. Set these up, roughly in order of effort.

## 1. AI referral visits

Visits from AI assistants usually carry a referrer from their site. Track these domains:

```
chatgpt.com, chat.openai.com, perplexity.ai, gemini.google.com,
copilot.microsoft.com, claude.ai
```

- **GA4:** Admin > Data display > Channel groups. Create a channel group with an "AI assistants" channel, condition "Source matches regex" `chatgpt\.com|chat\.openai\.com|perplexity\.ai|gemini\.google\.com|copilot\.microsoft\.com|claude\.ai`, placed above "Referral".
- **PostHog:** filter or break down `$referring_domain` by the same list, save it as an insight, and add it to a dashboard.
- **Plausible, Fathom, Vercel Analytics:** filter the referrer or source by the same domains.

Ask the user which tool they use and give the steps for that one. If the menus may have moved, say so.

Some engines tag the links they show. ChatGPT cited links can carry `utm_source=openai` or `utm_source=chatgpt.com`, depending on where in the answer the link appears. Count visits with either value as AI traffic. In GA4, add "Session source matches regex `chatgpt\.com|openai`" to the same channel. In PostHog, break down by `utm_source`. A visit can carry the tag with no referrer, or the referrer with no tag.

Many AI visits arrive with no referrer and no tag: copied links, app traffic, a buyer who read the answer and typed the brand into Google later. So referral counts undercount. Google AI Mode and AI Overview clicks arrive as ordinary Google organic search, and analytics cannot tell them apart from a normal search click. Treat Google's AI surfaces as invisible in analytics and measure them by the answers themselves.

## 2. AI crawler hits in server logs

Referrals show people. Server logs show engines fetching pages, which happens first. If the user can export access logs, or use Vercel, Netlify or Cloudflare log views, count hits by bot and page:

```bash
grep -Eio "OAI-SearchBot|ChatGPT-User|GPTBot|PerplexityBot|Perplexity-User|Claude-SearchBot|Claude-User|ClaudeBot|bingbot|Googlebot|DuckAssistBot|MistralAI-User" access.log | sort | uniq -c | sort -rn
grep -Ei "ChatGPT-User|Perplexity-User|Claude-User|MistralAI-User" access.log | awk '{print $7}' | sort | uniq -c | sort -rn | head -30
```

The first counts hits per bot. The second lists the pages that user-triggered fetchers read most, which are the pages AI is answering from right now. User agents can be faked. For a firm number, check the IP against each vendor's published ranges. Record the last 30 days as a baseline.

## 3. "How did you hear about us"

Add "ChatGPT or another AI assistant" as an option to the signup, demo or onboarding form, plus a free-text box. Self-reported source catches the visits the referrer misses.

## 4. Signups and demos from AI

Tie the AI referral channel to the conversion event the user already tracks: signup, demo booked, trial started. In GA4, mark that event as a key event and compare it by channel. In PostHog, build a funnel from `$pageview` with an AI referring domain to the signup event.

## 5. The softer signals

Branded search impressions in Search Console, and direct traffic. Both tend to rise when AI names a brand more often, but both have other causes. Use them as supporting evidence, never as proof.

## Write it down

Add a measurement section to the report: what is tracked now, where, and the baseline numbers for the last 30 days, so the rerun can compare. Without a baseline, the rerun can show visibility movement but not business impact.
