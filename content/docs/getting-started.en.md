---
title: "Getting started"
description: "Install the plugin, then let the size of the task decide how much process it gets."
seo:
  title: "Getting Started with hiway-kit — Claude Code & Codex Setup"
  description: "Install hiway-kit for Claude Code, Codex, or Antigravity, run your first plan-task and auto-dev loop, and verify completion by command exit code."
publishDate: 2026-10-02
lastmod: 2026-11-22
weight: 1
---

## Before you install

You need the [Claude Code CLI](https://claude.com/product/claude-code) (`claude --version`). The kit's hooks run on your machine's `python3`, version 3.9 or newer; the macOS system Python qualifies. On an older interpreter the hooks do nothing and the session warns you once.

## Install in Claude Code

Pick **one** of two paths. Installing both loads every skill twice and mixes versions.

**From Anthropic's directory.** It is built into Claude Code, so there is no marketplace to add:

```text
/plugin install hiway-kit@anthropic-plugin-directory
```

**What the directory installs today** is an older version that has passed Anthropic's review, and it has the hooks. It can trail the repository, so check the installed version before using features from the [latest repository release](/changelog/).

**What changes next.** The version headed to the directory is a reduced edition, and it has not passed review yet. The directory accepts command hooks, script files and some agent settings only from Verified organizations, so that edition is built from a branch of the kit without them. Compared with the repository release, it has no hooks (no rule injection at session start, no sensitive-path guard, no auto-format and no stop-time checks), no Python tools and no `code-intel`, `session-history` or `harness-export` skills, and agents that change files run without worktree isolation — they return their changes without committing, one at a time. Once it passes review, the directory switches to it. For the latest release and the full kit, use the repository marketplace below.

**From the repository as a marketplace.** This tracks `main` as soon as you update, and it includes the hooks:

```text
/plugin marketplace add This-HW/hiway-kit
/plugin install hiway-kit@hiway-kit
```

To update later, refresh the marketplace and the new version is picked up:

```text
/plugin marketplace update hiway-kit
```

### Installing changes the whole machine

Plugins install at user scope. Installing, updating or removing one changes hook registration and rule injection for every session on the machine, including sessions that are already running: they keep the context they started with, but their hooks may stop resolving. Do it when no long task is in flight, or restart running sessions afterwards.

Don't run two kits that ship the same skills at the same time. There is no plugin aliasing, so both register.

## Your first task

When your install includes the hooks, the kit injects its rules and a short workflow note at session start; the skills and agents work either way. From there, the size of the task decides the path:

| Size | Path |
| --- | --- |
| Small, or a bug fix | Implement directly and verify with the completion command |
| Medium | `/plan-task`, then `/auto-dev` |
| Large new feature | `/brainstorming`, then `/plan-task`, then `/auto-dev` |

`plan-task` owns the size call. For Medium and Large work it writes `docs/plans/<date>-<slug>/plan.md`, and its `## 완료 조건` (completion conditions) section lists commands, not descriptions. `auto-dev` turns those commands into checklist items and marks an item as passed only when its command exits 0.

Questions that come up along the way are graded. Only P0 (data integrity, security, money, core business) stops the work and asks you; the rest gets a stated default.

Other skills you will reach for: `/review` for a lint, adversarial review and, when sensitive files changed, a security pass over your current changes; `/debug` with an error or traceback; `/test` to run the suite and fix failures. The [concepts page](/docs/concepts/) explains the ideas behind them.

## Codex {#codex}

To use the hooks in Codex, add the GitHub repository as a plugin marketplace:

```bash
codex plugin marketplace add This-HW/hiway-kit
codex plugin add hiway-kit@hiway-kit-marketplace
codex plugin list   # shows hiway-kit@hiway-kit-marketplace
```

To install from an existing local checkout, pass its path to `codex plugin marketplace add`.

**OpenAI's plugin directory.** The kit also has a [public page in OpenAI's plugin directory](https://chatgpt.com/plugins/plugins_6abc67995c388191977668e2923ed962). That edition contains the skills only, with no hooks and no agents, so nothing injects the rules at session start. The directory and the repository marketplace have separate release paths, so their versions can differ; the page shows the version it offers. The steps in this section are for the repository marketplace.

**Approve the hooks.** After installing from the repository marketplace, start an interactive `codex` session in your project and approve the hooks when Codex asks. Codex 0.164 or later asks again after each kit update, and the hooks do not run until you approve them. With non-interactive `codex exec` there is no prompt, so hooks stay skipped unless you pass `--dangerously-bypass-hook-trust`; use it only where you already trust the plugin.

Even without hooks, the rules still reach Codex through `AGENTS.md` (export them with `/harness-export`). Codex exposes no subagents, so skills that name an agent perform the same contract inside the session.

To remove:

```bash
codex plugin remove hiway-kit@hiway-kit-marketplace
codex plugin marketplace remove hiway-kit-marketplace
```

## Antigravity {#antigravity}

Install straight from the GitHub repository (`agy` finds `plugins/common` in it), or validate and install from a local clone:

```bash
agy plugin install https://github.com/This-HW/hiway-kit
# or, from a local clone:
agy plugin validate /path/to/hiway-kit/plugins/common
agy plugin install /path/to/hiway-kit/plugins/common
agy plugin list   # shows hiway-kit
```

Antigravity recognizes the skills but not the `rules/` directory or the agents (their `model:` frontmatter keeps them out), so the rules reach it only through `AGENTS.md` or `GEMINI.md`; run `/harness-export` in your project. No official public registry is confirmed for Antigravity. Remove with `agy plugin uninstall hiway-kit`.
