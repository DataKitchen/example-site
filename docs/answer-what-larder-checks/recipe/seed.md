<!-- template:answer-page@1 part:brief -->
Write a page for the DocKitchen Labs website that answers one question about Larder.

**The question (the page title):** What does Larder check in a runbook?

**Who asks it:** Someone who keeps a team's runbooks and wants to know what a passing Larder check proves before they rely on it. They know the shell and Markdown and have not run Larder yet.

**What the answer must cover:**

- A runbook, for Larder, is a Markdown file: each `##` heading is a step, and the shell code blocks under it are the step's commands.
- Larder runs each step's commands in order, in a sandbox: a throwaway container started for that runbook and removed after it.
- A step fails when a command exits with a code other than 0. Larder stops that runbook at the first failing step and moves on.
- For each failing step it reports the file, the step heading, the command, its exit code and the last 20 lines of output.
- It skips code blocks marked `manual`.
- What it does not check: it does not fix runbooks, does not check the prose, and does not tell you whether a step that passed did the right thing. A passing check means every command ran and exited 0.
- How to run it: `pipx install larder`, then `larder check runbooks/`.

**Facts to use:** `pipx install larder`, `larder check runbooks/`, A step fails on an exit code other than 0, The report shows the last 20 lines of a failing command's output

**Pages it may link to (if any):** 

In the Answer, name Larder first and answer the reader's problem directly. Use only the brief, the facts above and
the Larder fact sheet below. If a fact is missing, leave a bracketed slot such as `[fact needed: ...]` instead of
making one up.

<!-- template:answer-page@1 part:labs -->
## DocKitchen Labs house rules (every DocKitchen Labs document)

- Plain words. Say "use", not "leverage"; say what a command does, not what it "enables". A reader who runs
  runbooks at 2am wants the fact, not the pitch.
- No em dashes and no en dashes. Use a period, a comma, a colon or parentheses. A numeric range takes a hyphen or
  the word "to".
- Name Larder in the first sentence of an answer page's Answer ("Larder checks ..."), so a quoted first sentence
  still says which tool it is about. In release notes, name Larder and the version in the first sentence.
- Second person, active voice, short sentences. The house style is `skills/writing-editor/SKILL.md`.
- Use only the facts on this sheet and in the brief. Never invent a user, a company, a number, a quote, a date or a
  story. When the text needs one, leave a bracketed slot such as `[story needed: a runbook that went stale]` and
  ask for it.

## Larder fact sheet

What it is:

- Larder is an open-source command-line tool from DocKitchen Labs, under the Apache 2.0 license. It checks that a
  team's runbooks still work.
- A runbook, for Larder, is a Markdown file. Each `##` heading is a step, and the shell code blocks under it are
  the step's commands.

What it checks:

- Larder runs each step's commands, in order, in a sandbox: a throwaway container started for that runbook and
  removed after it. Nothing runs on the machine that called Larder.
- A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first
  failing step and moves on to the next runbook.
- For each failing step it reports the runbook file, the step heading, the command, its exit code and the last 20
  lines of its output.
- It skips a code block whose info string says `manual` (for example ` ```sh manual `), for steps a person must do
  by hand, such as approving a change.
- It does not fix runbooks, does not check the prose around the commands, and does not tell you whether a step
  that passed did the right thing. A passing check means every command ran and exited 0.

Install and run:

- Install: `pipx install larder`. Larder needs Python 3.10 or later and Docker or Podman for the sandbox.
- Run: `larder check runbooks/` checks every Markdown file under `runbooks/`. `larder check runbooks/deploy.md`
  checks one file.
- Exit codes: 0 when every step passes, 1 when any step fails, 2 for a usage error (a bad flag, or no Docker or
  Podman found).
- In CI: run `larder check runbooks/` as a job step. Exit code 1 fails the job, so a broken runbook fails the build.

Larder 1.4 (released 2026-12-10):

- `larder check --changed` checks only the runbooks that changed since the main branch (it compares with
  `origin/main` by default; `--base <ref>` picks another ref). In CI this turns a full run into a run of the files a
  pull request touched.
- `--format junit` writes the results as a JUnit XML report (to `larder-report.xml`, or the path given with
  `--output`), which most CI systems show as a test report. The default format is still plain text.
- Step timeouts: a code block can set `timeout=<seconds>` in its info string (` ```sh timeout=600 `). The default
  timeout is now 300 seconds per step. A step that runs longer fails and is reported as timed out. The `--timeout <seconds>` flag sets the limit for a whole run; `0` turns it off.
- `--env-file <path>` passes the variables in a file into the sandbox. Their values never appear in the report.
- Fixed: when a command's output did not end with a newline, its last line ran into the next line of the report.
- Upgrade: `pipx upgrade larder`.
- Upgrade note: before 1.4 a step had no timeout. A step that takes longer than 300 seconds now fails. Set
  `timeout=` on its code block, or run with `--timeout 0` to turn the default off.
- Upgrade note: Larder 1.4 needs Python 3.10 or later. Larder 1.3 ran on Python 3.9.

<!-- template:answer-page@1 part:rules -->
## Rules

- The first sentence of the Answer names Larder.
- Use only facts from the brief and _shared/labs.md.

<!-- template:answer-page@1 part:shape -->
The title is the question and ends in a question mark. Then, in this order:

1. `## Answer`: one paragraph of 40 to 60 words that answers the question on its own. Its first sentence names
   Larder.
2. The body: one or two `##` sections with the steps, the commands or the explanation, in the house voice. Put each
   command in a code block.
3. `## FAQ`: three questions a reader asks next, each a `###` heading with a short answer. The FAQ is the last
   section.

<!-- template:answer-page@1 part:inputs -->
## Inputs

Who asks it and what they already know:

Someone who keeps a team's runbooks and wants to know what a passing Larder check proves before they rely on it. They know the shell and Markdown and have not run Larder yet.

Facts the answer must use (versions, commands, numbers):

- `pipx install larder`
- `larder check runbooks/`
- A step fails on an exit code other than 0
- The report shows the last 20 lines of a failing command's output

What the answer must cover:

- A runbook, for Larder, is a Markdown file: each `##` heading is a step, and the shell code blocks under it are the step's commands.
- Larder runs each step's commands in order, in a sandbox: a throwaway container started for that runbook and removed after it.
- A step fails when a command exits with a code other than 0. Larder stops that runbook at the first failing step and moves on.
- For each failing step it reports the file, the step heading, the command, its exit code and the last 20 lines of output.
- It skips code blocks marked `manual`.
- What it does not check: it does not fix runbooks, does not check the prose, and does not tell you whether a step that passed did the right thing. A passing check means every command ran and exited 0.
- How to run it: `pipx install larder`, then `larder check runbooks/`.
