# Devtool track

Use this track when the product is an SDK, API, CLI, framework, package, database, infrastructure service or other developer tool. Coding agents such as Claude Code and Cursor choose tools, write install commands and copy examples from your docs. One stale line can cost an install, so test the agents directly and run this track next to steps 2 to 8 of the main loop.

Acme Events is a made-up event API with an npm package `acme-events`. Every example below is a pattern.

## What to test

Each question below becomes at least one task in the test log.

1. Does an agent recommend the product when asked for a tool that does its job, with the product unnamed?
2. When the product is named, does the agent describe its capabilities and limits correctly?
3. Can an agent install and use the product from the public docs alone?
4. Can it finish real tasks with the API without getting stuck?
5. Does it copy outdated code from your docs, blog posts or old repositories?

## How to test

1. Create a clean, disposable project for each supported stack. Start blank every time.
2. Give the agent the task and nothing else. Leave out the link to the right docs page, because buyers never supply it. Never write "this app" or "my project": agents go looking for a project on disk.
3. Test several agents, for example Claude Code and Cursor, and record for each run the agent, model, version, tools enabled, repository state and exact prompt.
4. Use sandbox accounts and disposable secrets. Production credentials stay out of every test.
5. Run the code the agent wrote. Generated code that was never executed proves nothing. Check exit codes, test results, API responses and side effects.
6. Start the agent from an empty temporary folder and give it only the prompt. An agent session inherits the user's `CLAUDE.md`, memory and project files, any of which can name or recommend the product. If a session cannot be started clean, label the column "possibly contaminated".

Also run one task with web access turned off, asking the agent to write the code from memory. Compare package name, import paths, method names, API version and auth setup with the current docs. Whatever it gets wrong came from old docs, blog posts and Stack Overflow, and those are the pages to fix or mark as outdated.

Example task prompts.

```
Add webhooks to this Express app using Acme Events.
Send a "user.created" event and verify the signature on the receiving end.
```

```
I need a hosted event API for a Next.js app. What would you use?
```

For each supported stack, the agent must be able to do these eight things. Record the first one it cannot do.

1. Find the correct package, SDK or CLI.
2. Select a compatible version.
3. Install it with the documented command.
4. Configure authentication safely.
5. Complete the quickstart.
6. Make a real API call or finish a meaningful task.
7. Handle errors and common setup failures.
8. Verify the result with a test or observable output.

## Test log

One row per task per agent. Save the transcript of every failure.

```markdown
| Task | Agent | Result | Where it failed |
|---|---|---|---|
| Install SDK, send first event | Claude Code | pass | none |
| Install SDK, send first event | Cursor | fail | used acme-events@1.x, current is 3.x |
| Verify webhook signature | Claude Code | fail | copied deprecated verifySig() from a 2024 blog post |
| Recommend an event API | Claude Code | not mentioned | recommended Inngest and Svix |
```

Report the installation success rate as passed tasks over all tasks, with the task count beside it.

## Fix what the log shows

Read the transcript where the agent stalled, then fix that exact page.

| Failure | Fix |
|---|---|
| Wrong package name or version | Put the current install command first in the README and the docs. Mark old versions as deprecated on their pages. |
| Deprecated API calls | Remove or redirect old examples. Add a banner to old posts that names the function that replaced the old one. |
| Hard setup steps | Write authentication and setup as numbered, copyable steps with exact commands, environment variable names and expected output. |
| Missing prerequisites or hidden context | State every prerequisite and every required environment variable. Make each example run without unstated configuration. |
| Docs that differ from real API behavior | Fix the docs or the API, then add a regression test. |
| Essential content that needs a browser or JavaScript to appear | Publish it as crawlable text. |
| Agent never recommends the product | Treat it as a discovery gap in the main loop. Find the pages the agent's answer relied on. |

## Make the docs agent-readable

Check each item against the current release.

- The first lines say what the product does and when to use it.
- The shortest working quickstart sits near the top.
- Exact package names, supported versions and commands appear in text.
- Prerequisites and required environment variables are listed.
- Authentication, permissions, scopes and secret handling are documented.
- Examples are copyable and run as written.
- Expected output and a verification step follow each example.
- Errors, limits, compatibility and migration paths have their own sections.
- The API reference, examples and changelog match the current release.

An `llms.txt` file and plain-markdown copies of key docs may help. Test it. Run the same tasks with and without them, and keep them only if the pass rate rises.

Get the latest version from the registry (`curl -s https://registry.npmjs.org/<pkg>/latest` or `curl -s https://pypi.org/pypi/<pkg>/json`) and compare it with the version the examples use. Flag examples on an old major version, deprecated methods the changelog mentions, and imports the current package no longer exports.

## Rerun

After each fix, rerun the same tasks in clean projects. Turn each fixed failure into a regression test that a later release can break and the rerun will catch. Rerun the whole set after every major release and every breaking change.

Done when every task has an executed pass or fail result, every failure has a named page, SDK or API fix with a deployment date, and the rerun after the fix has passed or the remaining failure is logged with its cause.
