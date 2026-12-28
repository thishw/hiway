---
title: "hiway-kit"
description: "hiway-kit is a plugin of agents, skills and rules for coding agents. It plans before it builds, reviews adversarially, and treats done as the output of a command."

hero:
  headline: "hiway-kit — A workflow plugin for coding agents"
  slogan: "Done is an exit code, not a claim."
  lede: "hiway-kit is a plugin of agents, skills and rules for Claude Code, Codex and Antigravity. Larger work goes through a plan before any code, and a task counts as finished only when the command that checks it exits 0."
  primary: "Install for Claude Code"
  secondary: "Read the getting-started guide"

problem:
  heading: "An agent without a plan finishes early."
  body: |
    Ask a coding agent for a feature and it starts typing at once. An hour later it reports that everything is done. Often a requirement nobody pinned down was guessed, the test it mentions never ran, or a module boundary the design relied on quietly broke.

    The agent isn't lying. It has nothing to check its work against except its own judgment. **hiway-kit gives it something else to check against:** a plan whose completion conditions are written as commands, and a gate that reads exit codes instead of sentences.

how:
  heading: "How it works"
  intro: "Two gates and a loop between them. People decide at the gates; the loop runs on its own until it finishes, hits a guard, or meets a question only you can answer."
  svg:
    alt: "Work passes a planning gate, runs through a build loop, then reaches a verification gate. A verify command that exits 0 leads to done; any other exit code sends the work back into the loop."
    gate1: "Planning gate"
    gate1_sub: "plan-task"
    loop: "Build loop"
    loop_sub: "auto-dev"
    gate2: "Verification gate"
    gate2_sub: "verify → exit 0"
    done: "done"
    fail: "exit ≠ 0: back into the loop"
    fail_short: "exit ≠ 0"
  stations:
    - title: "Planning gate"
      body: "Large features start with `brainstorming`; Medium and Large work is written up by `plan-task` into `docs/plans/<date>-<slug>/plan.md`. Each completion condition is a command you can run. Small fixes skip the ceremony."
    - title: "Build loop"
      body: "`auto-dev` works through the approved plan batch by batch. It keeps going on its own and stops for a P0 question, a guard, or the end of the plan."
    - title: "Verification gate"
      body: "A checklist item turns green only when its `verify` command runs and exits 0. Review and a security scan look at the change before it is merged back."

features:
  heading: "What the kit actually does"
  items:
    - title: "A planning gate"
      body: "Open questions are graded P0 to P3. Only P0 — data integrity, security, money, core business — stops the work and asks you. The rest gets a stated default and a note."
      where:
        label: "skills/plan-task"
        path: "tree/plugins/common/skills/plan-task"
    - title: "Adversarial review"
      body: "`review-code` reads a finished diff in a context separate from the author's, as four personas: a hacker, Murphy, your future self and a picky user. `multi-perspective-review` takes a design through up to ten viewpoints."
      where:
        label: "agents/review-code.md"
        path: "blob/plugins/common/agents/review-code.md"
    - title: "Done is decided by a command"
      body: "“Done” is not a judgment. Until the verification command has been run fresh and its output read, the agent reports “implemented, not yet verified” and lists what is left."
      where:
        label: "rules/definition-of-done.md"
        path: "blob/plugins/common/rules/definition-of-done.md"
    - title: "Learning from failures"
      body: "Review and validation findings go into a feedback ledger under `.git/kit/`, capped, de-duplicated and decaying. The next session starts with the recurring ones as lessons."
      where:
        label: "tools/feedback_ledger.py"
        path: "blob/plugins/common/tools/feedback_ledger.py"
    - title: "Boundaries checked by your own tools"
      body: "If your project already runs a boundary checker such as import-linter or dependency-cruiser, `plan-task` writes its command into the plan's completion conditions. If there is none, the plan says so; adopting one stays your call."
      where:
        label: "plan-task/references/boundary-check.md"
        path: "blob/plugins/common/skills/plan-task/references/boundary-check.md"
    - title: "Code navigation and change previews"
      body: "Use `code-intel` for structural search and rule-based change previews with an installed ast-grep, or for definitions, references and diagnostics with a supported language server. Previews leave the source files alone. Run language servers only in workspaces you trust."
      where:
        label: "skills/code-intel"
        path: "tree/plugins/common/skills/code-intel"
    - title: "Find decisions from earlier sessions"
      body: "`session-history` searches the local Codex or Claude Code session logs you select and points to the source file and line."
      where:
        label: "skills/session-history"
        path: "tree/plugins/common/skills/session-history"
    - title: "See which files your agents load"
      body: "`context-audit` lists the instruction files, rules, skills and settings in your project and when Claude Code, Codex, Antigravity, Cursor and Hermes load them, according to each one's documentation. It points out files that are likely to be ignored, cut off or loaded twice, and proposes trims. It changes nothing unless you ask. In Claude Code it runs only when you call `/context-audit`."
      where:
        label: "skills/context-audit"
        path: "tree/plugins/common/skills/context-audit"
    - title: "More than one harness"
      body: "Claude Code, Codex and Antigravity can use the shared skills and rules. Dedicated subagents and blocking hooks are available in Claude Code; the repository marketplace install always includes the hooks. The matrix below shows how each host loads the kit."
      where:
        label: "README: Where it runs"
        path: "blob/README.md#where-it-runs"
  note: "[Development notes: C/C++ indexing and project setup](/blog/code-navigation-and-project-setup/)"

harnesses:
  heading: "Where it runs"
  intro: "The table describes the repository release on each host. Features depend on the version you install and on the host's support for skills, rules and hooks."
  columns: ["Rules", "Skills", "Subagents", "Blocking hooks"]
  rows:
    - name: "Claude Code"
      cells:
        - { state: "yes", text: "Injected at session start (repository marketplace install)" }
        - { state: "yes", text: "Native" }
        - { state: "yes", text: "Yes" }
        - { state: "yes", text: "Yes (repository marketplace install)" }
    - name: "Codex"
      cells:
        - { state: "yes", text: "Injected after you trust the hooks; AGENTS.md as fallback" }
        - { state: "yes", text: "All recognized" }
        - { state: "no", text: "No — skills run in the session" }
        - { state: "no", text: "No" }
    - name: "Antigravity"
      cells:
        - { state: "part", text: "Only through AGENTS.md or GEMINI.md" }
        - { state: "yes", text: "Recognized" }
        - { state: "no", text: "No" }
        - { state: "no", text: "No" }
  note: "In Claude Code, Anthropic's directory currently installs an older version that has the hooks. The edition planned for it has none and has not passed review yet; once the directory switches to it, rules are not injected and nothing is blocked there. For the full kit, use the repository marketplace. Approve the hooks when Codex asks. Codex 0.164 or later asks again after each kit update, and the hooks do not run until you approve them. The [getting-started guide](/docs/getting-started/#codex) shows how."

install:
  heading: "Install"
  claude:
    title: "Claude Code"
    body: "Right now, Anthropic's built-in directory installs an older version that has passed review. It has the hooks, but it can trail the repository release shown above. The version headed there next is a reduced edition: no hooks (no rule injection, sensitive-path guard, auto-format or stop-time checks), no Python tools, fewer skills, and file-changing agents without worktree isolation. It has not passed review yet. For the latest release and the full kit, use the repository marketplace."
    alt: "Or add this repository as a marketplace to track `main` directly and get the full kit. Hooks run on your machine's `python3` (3.9 or newer). Pick one: installing both loads every skill twice and mixes versions."
    after: "Plugins install at user scope, so this changes every session on the machine, including ones already running. Install when no long task is in flight. From the repository marketplace, update with `/plugin marketplace update hiway-kit`."
  others:
    - title: "Codex"
      body: "Add the GitHub repository as a plugin marketplace in Codex, then approve the hooks. [Steps](/docs/getting-started/#codex). The kit is also in [OpenAI's plugin directory](https://chatgpt.com/plugins/plugins_6abc67995c388191977668e2923ed962), with the skills only: no hooks and no agents."
    - title: "Antigravity"
      body: "Install straight from the GitHub repository, or validate and install `plugins/common` from a local clone. [Steps](/docs/getting-started/#antigravity)."

closing:
  label: "Get started"
  line: "Start with a plan. Finish with an exit code."
  primary: "Get started"
  secondary: "Source on GitHub"
---
