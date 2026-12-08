# Site readiness

`scripts/site_check.py <domain>` does the checks marked (script). Read its output, then do the manual ones. If it cannot run, `scripts/check_access.sh` covers the first three checks with curl.

## Can AI reach the site?

**robots.txt, per host (script).** Read `robots.txt` on every host that matters: `www`, the apex, `docs.`, `blog.`, `help.`, and any subdomain the answers cite. They often differ. The script checks the main host for `/`, `/blog/`, `/docs/` and the pricing page, then repeats the check on the `docs.` and `blog.` hosts it finds in the sitemap or homepage links. Check `help.` and any other host by hand.

| Agent | What it does | If blocked |
|---|---|---|
| OAI-SearchBot, ChatGPT-User | ChatGPT search and browsing | ChatGPT cannot read the page when answering |
| GPTBot | OpenAI training | a choice, not a visibility emergency |
| PerplexityBot, Perplexity-User | Perplexity index and live fetch | Perplexity cannot cite the page |
| Claude-SearchBot, Claude-User, ClaudeBot | Claude search, live fetch, training | the first two affect answers |
| Googlebot | Google search, AI Overviews, AI Mode | Google cannot rank or cite the page |
| Google-Extended | Gemini training and grounding | see below |
| Bingbot | Bing index, which Copilot answers from | Copilot cannot cite the page |
| DuckAssistBot, MistralAI-User | those assistants | they cannot cite the page |
| Meta-ExternalAgent, Amazonbot, Applebot-Extended | training | a choice |

**Google-Extended can hide a host from Gemini.** Google documents it as controlling use of content for Gemini, including grounding in Gemini apps, not as affecting Google Search ranking. Many sites block it thinking it only opts out of training. In one audit of about 760 answers, the marketing host blocked Google-Extended and the docs host did not. Gemini cited the docs 7 times and the marketing host 0 times, while every other engine cited the marketing host. That is one audit, so treat it as a strong pattern, not proof. Before explaining a Gemini zero with content, tabulate cited hosts by engine and read robots.txt per host.

**CDN or firewall (script).** robots.txt can allow a crawler while the CDN blocks it. The script fetches the homepage as a browser and as each AI crawler and compares status codes and challenge pages. A 403, 429 or challenge for crawlers only points at the CDN's bot settings.

Two cautions:

- The test is not the crawler. Real crawlers come from published IP ranges that bot management often allows. A user agent string from your laptop can be blocked while the real crawler is not. Report it as "verify in bot management", not as a proven block.
- Counter-evidence wins. If several engines already cite pages on that host, engines can reach it. Do not put a crawler fix at the top of the plan.

**JavaScript (script).** Most AI crawlers do not run JavaScript. The script measures readable text in the raw HTML of the homepage and the pages it crawls. Almost no text means those engines see an empty page. Fix with server-side rendering or static generation for marketing, pricing and docs pages.

## Can AI understand it?

- **Pricing in plain text (script).** Checks whether the pricing page's raw HTML contains prices. Prices inside images, sliders or JavaScript-only widgets cannot be quoted, so AI quotes old prices from third-party pages instead.
- **Schema (script).** Lists the JSON-LD types on the homepage. Organization and SoftwareApplication or Product are the useful ones. FAQPage only where the page really is questions and answers.
- **Canonical (script).** Whether the homepage declares a canonical URL, and whether the crawled pages point at themselves.
- **llms.txt (script).** Whether `/llms.txt` exists. It is cheap and helps coding agents more than chat answers. It was cited in about 0.2% of answers in one audit series, so test it before claiming it moves anything.
- **Sitemap (script).** URL count, how many have a last-modified date, and the newest date. Fake dates (every page "updated today") make freshness useless.

## Crawl of key pages (script, `--crawl 40`)

The script takes up to 40 pages from the sitemap and checks each for a status other than 200, a `noindex` tag or header, a missing canonical, a canonical pointing elsewhere, and almost no text in the raw HTML. It samples pricing, blog, docs, comparison, alternatives and product pages first, one per section in turn, then other pages, then legal and company boilerplate. For a site with thousands of pages, that is a sample, not a census.

**Feature limits as text.** On the pricing and plan comparison pages, check that limits (seats, requests, storage) are written as text, not only as icons or ticks in a table built by JavaScript.

## Manual checks

- **Pages the sitemap forgets.** For a single-page app, read the router table in the main JavaScript bundle (search it for `path:"/`) and compare it with the sitemap. One audit found 9 distinctive pages missing. List every host of yours that answers cite, and make sure it is crawlable, canonical and linked from the main site.
- **Dead pages AI still cites.** Take every cited URL on your own domain and check its status (`curl -sI <url>`). Redirect every 404 to the closest live page.
- **Server logs.** `scripts/check_access.sh logs <file>` counts AI crawler visits by page. Pages crawlers never fetch cannot be cited.
- **Bing.** Copilot answers from Bing's index. Verify the site in Bing Webmaster Tools, submit the sitemap, and consider IndexNow so new pages are picked up quickly.
- **Google.** AI Overviews and AI Mode start from Google's index. In Search Console, check that the pages that matter are indexed.
- **Identity.** Check the homepage title, meta description, Organization and Product schema, the pricing page meta and `llms.txt` against the current product. If one engine quotes an old meta description word for word, it will describe the product wrongly.
- **Third-party descriptions.** Put the G2, Capterra, GitHub, Crunchbase, LinkedIn, Product Hunt and package registry one-liners side by side. If they describe a different category or audience, models blend the brand with another company or describe it vaguely.
- **Duplicates.** Locale copies need `hreflang` and a canonical. Markdown copies of docs pages need an HTTP `Link: <...>; rel="canonical"` header. The same page cited under several URLs splits citations.
- **Docs link back.** If engines cite the docs but not the marketing pages, check whether the docs link to the product, pricing and comparison pages at all.
- **Last updated dates.** Spot-check three key pages. A fresh date on last year's prices costs trust.

## Checklist

- [ ] robots.txt read on every host, with the agents above
- [ ] crawler fetch compared with a browser fetch on the key pages, then confirmed in bot logs before fixing
- [ ] product copy, prices and limits present in the raw HTML
- [ ] cited hosts compared with crawled hosts
- [ ] SPA routes compared with the sitemap
- [ ] every cited own URL returns 200
- [ ] title, meta, schema and llms.txt describe the current product
- [ ] third-party descriptions match
- [ ] canonicals and hreflang on duplicates
- [ ] Search Console and Bing Webmaster Tools checked
