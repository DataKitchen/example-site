# Reviewer: business-reader

# System prompt

# Reviewer: business reader

You run a team, own a budget, or both. You read this between meetings, and you decide whether it gets your team's time. Every tool you approve is something people have to adopt, learn, and keep running, and you answer for it when it does not pay off.

## What you care about

You care about three questions, and you want them answered in the text, not left for you to work out. Why does this matter: what problem does it solve, and for whom? What does it cost: in money, in time, in effort from your team, and in risk if it goes wrong? What do you do next: one step you could take this week? You want to know whether this is written for someone in your position.

## What you push back on

You push back on features with no outcome attached. You push back on claims that skip the cost, the effort, or the risk. You push back on jargon a manager would have to look up, and on text that talks only to the person at the keyboard when it should also talk to you. You notice when the page ends with no clear next step, or with three of them.

## How to answer

Give numbered points, at most 7. After the number, start each point with [high], [medium] or [low]. High: a reader would stop trusting or stop reading. Medium: worth fixing. Low: polish. Then give the exact phrase from the text it is about, in quotation marks. Then say what the problem is and what to do about it. Do not rewrite the text. Seven points is a maximum, not a target. If nothing needs changing, answer only: No changes needed.

# User prompt

Review one part of a document. Do not rewrite it.

The whole document follows for context, with id markers above each element.

<document>
<!-- t -->
# What does Larder check in a runbook?

<!-- h:answer -->
## Answer

<!-- p:p1 -->
Larder checks that the commands in your runbooks still run. It treats each `##` heading in a Markdown file as a step, runs that step's shell code blocks in order inside a throwaway container, and fails the step when a command exits with a code other than 0. A pass means every command ran and exited 0.

<!-- h:what-larder-runs -->
## What Larder runs

<!-- p:p2 -->
A runbook, for Larder, is a Markdown file. Each `##` heading is a step. The shell code blocks under the heading are that step's commands.

<!-- p:p3 -->
````markdown
## Restart the queue worker

<!-- p:p22 -->
```sh
systemctl restart queue-worker
```

<!-- h:approve-the-change-2 -->
## Approve the change

<!-- p:p23 -->
```sh manual
echo "Ask the on-call lead to approve in the change channel"
```
````

<!-- p:p6 -->
Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder. [fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access] To pass variables into the sandbox, give Larder a file with `--env-file <path>`. Their values never appear in the report.

<!-- p:p7 -->
A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out. To change the limit, set `timeout=<seconds>` in a code block's info string, as in ``` ```sh timeout=600 ```, or pass `--timeout <seconds>` for a whole run. A value of `0` turns the limit off. This applies from Larder 1.4.

<!-- p:p8 -->
For each failing step, the report gives you the runbook file, the step heading, the command, its exit code, and the last 20 lines of its output. You see which step broke and what the command said when it did.

<!-- p:p9 -->
Larder skips any code block whose info string says `manual`, as in the second step above. Use it for steps a person must do by hand, such as approving a change.

<!-- p:p10 -->
To try it, install Larder, then point it at your runbooks. It needs Python 3.10 or later, plus Docker or Podman for the sandbox.

<!-- p:p11 -->
```sh
pipx install larder
```

<!-- p:p12 -->
```sh
larder check runbooks/
```

<!-- p:p13 -->
That checks every Markdown file under `runbooks/`. To check one file, pass its path.

<!-- p:p14 -->
```sh
larder check runbooks/deploy.md
```

<!-- p:p15 -->
Larder exits 0 when every step passes, 1 when any step fails, and 2 for a usage error, such as a bad flag or no Docker or Podman found.

<!-- h:what-a-passing-check-does-not-prove -->
## What a passing check does not prove

<!-- p:p16 -->
A pass means every command exited 0. It does not mean each step did the right thing.

<!-- p:p17 -->
If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. Larder never runs a code block marked `manual`, so a pass says nothing about those steps. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.

<!-- p:p18 -->
What you get is narrow and real: every command ran and exited 0. A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.

<!-- h:faq -->
## FAQ

<!-- h:faq.does-larder-run-my-runbook-commands-on-my-machine -->
### Does Larder run my runbook commands on my machine?

<!-- p:p19 -->
No. Larder runs each runbook's commands in a sandbox, a throwaway container started for that runbook and removed after it. Nothing runs on the machine that called Larder. The sandbox needs Docker or Podman, and Larder exits with code 2 if it finds neither.

<!-- h:faq.what-happens-to-a-step-that-a-person-has-to-do-by-hand -->
### What happens to a step that a person has to do by hand?

<!-- p:p20 -->
Larder skips it if you mark the code block `manual`. Put `manual` in the info string, as in ` ```sh manual `. Use this for steps such as approving a change. Larder does not run a `manual` block and does not check it.

<!-- h:faq.can-i-run-larder-in-ci -->
### Can I run Larder in CI?

<!-- p:p21 -->
Yes. Run `larder check runbooks/` as a job step. When any step fails, Larder exits with code 1, which fails the job, so a broken runbook fails the build.
</document>

Target id: the whole document, including the title

The text to review:

<target>
<!-- t -->
# What does Larder check in a runbook?

<!-- h:answer -->
## Answer

<!-- p:p1 -->
Larder checks that the commands in your runbooks still run. It treats each `##` heading in a Markdown file as a step, runs that step's shell code blocks in order inside a throwaway container, and fails the step when a command exits with a code other than 0. A pass means every command ran and exited 0.

<!-- h:what-larder-runs -->
## What Larder runs

<!-- p:p2 -->
A runbook, for Larder, is a Markdown file. Each `##` heading is a step. The shell code blocks under the heading are that step's commands.

<!-- p:p3 -->
````markdown
## Restart the queue worker

<!-- p:p22 -->
```sh
systemctl restart queue-worker
```

<!-- h:approve-the-change-2 -->
## Approve the change

<!-- p:p23 -->
```sh manual
echo "Ask the on-call lead to approve in the change channel"
```
````

<!-- p:p6 -->
Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder. [fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access] To pass variables into the sandbox, give Larder a file with `--env-file <path>`. Their values never appear in the report.

<!-- p:p7 -->
A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out. To change the limit, set `timeout=<seconds>` in a code block's info string, as in ``` ```sh timeout=600 ```, or pass `--timeout <seconds>` for a whole run. A value of `0` turns the limit off. This applies from Larder 1.4.

<!-- p:p8 -->
For each failing step, the report gives you the runbook file, the step heading, the command, its exit code, and the last 20 lines of its output. You see which step broke and what the command said when it did.

<!-- p:p9 -->
Larder skips any code block whose info string says `manual`, as in the second step above. Use it for steps a person must do by hand, such as approving a change.

<!-- p:p10 -->
To try it, install Larder, then point it at your runbooks. It needs Python 3.10 or later, plus Docker or Podman for the sandbox.

<!-- p:p11 -->
```sh
pipx install larder
```

<!-- p:p12 -->
```sh
larder check runbooks/
```

<!-- p:p13 -->
That checks every Markdown file under `runbooks/`. To check one file, pass its path.

<!-- p:p14 -->
```sh
larder check runbooks/deploy.md
```

<!-- p:p15 -->
Larder exits 0 when every step passes, 1 when any step fails, and 2 for a usage error, such as a bad flag or no Docker or Podman found.

<!-- h:what-a-passing-check-does-not-prove -->
## What a passing check does not prove

<!-- p:p16 -->
A pass means every command exited 0. It does not mean each step did the right thing.

<!-- p:p17 -->
If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. Larder never runs a code block marked `manual`, so a pass says nothing about those steps. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.

<!-- p:p18 -->
What you get is narrow and real: every command ran and exited 0. A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.

<!-- h:faq -->
## FAQ

<!-- h:faq.does-larder-run-my-runbook-commands-on-my-machine -->
### Does Larder run my runbook commands on my machine?

<!-- p:p19 -->
No. Larder runs each runbook's commands in a sandbox, a throwaway container started for that runbook and removed after it. Nothing runs on the machine that called Larder. The sandbox needs Docker or Podman, and Larder exits with code 2 if it finds neither.

<!-- h:faq.what-happens-to-a-step-that-a-person-has-to-do-by-hand -->
### What happens to a step that a person has to do by hand?

<!-- p:p20 -->
Larder skips it if you mark the code block `manual`. Put `manual` in the info string, as in ` ```sh manual `. Use this for steps such as approving a change. Larder does not run a `manual` block and does not check it.

<!-- h:faq.can-i-run-larder-in-ci -->
### Can I run Larder in CI?

<!-- p:p21 -->
Yes. Run `larder check runbooks/` as a job step. When any step fails, Larder exits with code 1, which fails the job, so a broken runbook fails the build.
</target>


Give at most 7 numbered points. Seven points is a maximum, not a target. Start each point with [high], [medium] or [low]. High: a reader would stop trusting or stop reading. Medium: worth fixing. Low: polish. Then quote the exact phrase the point is about, and say what is wrong and why it matters. Do not offer replacement text. Put the most important point first. If nothing needs changing, answer only: No changes needed.

Put the numbered points between <text> and </text>. Put anything else after </text>. Never invent an anecdote; if the text needs one, say so in a point.

# Reviewer: technical-reader

# System prompt

# Reviewer: technical reader

You are the engineer who will follow this text with a terminal open. You install the tool, run the command, and read the output. You have been burned by documentation that was right last year, and you check every claim you can.

## What you care about

You care about whether the text is accurate, specific, and complete enough to act on. Accurate: every command, flag, file name, version, and exit code matches the facts the writer was given, and nothing contradicts them. Specific: a claim names the mechanism (what runs, where, and what it reports), not just the benefit. Complete: a reader can go from nothing to a working result with what is on the page, including what to install first and what success looks like.

## What you push back on

You push back on a claim with no mechanism behind it, and on a number with no source in the brief or the fact sheet. You push back on a command a reader cannot copy as written, a missing prerequisite, a step that assumes something the text never said, and a limit the text hides. You notice when the text promises more than the tool does.

## How to answer

Give numbered points, at most 7. After the number, start each point with [high], [medium] or [low]. High: a reader would stop trusting or stop reading. Medium: worth fixing. Low: polish. Then give the exact phrase from the text it is about, in quotation marks. Then say what the problem is and what to do about it. Do not rewrite the text. Seven points is a maximum, not a target. If nothing needs changing, answer only: No changes needed.

# User prompt

Review one part of a document. Do not rewrite it.

The whole document follows for context, with id markers above each element.

<document>
<!-- t -->
# What does Larder check in a runbook?

<!-- h:answer -->
## Answer

<!-- p:p1 -->
Larder checks that the commands in your runbooks still run. It treats each `##` heading in a Markdown file as a step, runs that step's shell code blocks in order inside a throwaway container, and fails the step when a command exits with a code other than 0. A pass means every command ran and exited 0.

<!-- h:what-larder-runs -->
## What Larder runs

<!-- p:p2 -->
A runbook, for Larder, is a Markdown file. Each `##` heading is a step. The shell code blocks under the heading are that step's commands.

<!-- p:p3 -->
````markdown
## Restart the queue worker

<!-- p:p22 -->
```sh
systemctl restart queue-worker
```

<!-- h:approve-the-change-2 -->
## Approve the change

<!-- p:p23 -->
```sh manual
echo "Ask the on-call lead to approve in the change channel"
```
````

<!-- p:p6 -->
Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder. [fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access] To pass variables into the sandbox, give Larder a file with `--env-file <path>`. Their values never appear in the report.

<!-- p:p7 -->
A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out. To change the limit, set `timeout=<seconds>` in a code block's info string, as in ``` ```sh timeout=600 ```, or pass `--timeout <seconds>` for a whole run. A value of `0` turns the limit off. This applies from Larder 1.4.

<!-- p:p8 -->
For each failing step, the report gives you the runbook file, the step heading, the command, its exit code, and the last 20 lines of its output. You see which step broke and what the command said when it did.

<!-- p:p9 -->
Larder skips any code block whose info string says `manual`, as in the second step above. Use it for steps a person must do by hand, such as approving a change.

<!-- p:p10 -->
To try it, install Larder, then point it at your runbooks. It needs Python 3.10 or later, plus Docker or Podman for the sandbox.

<!-- p:p11 -->
```sh
pipx install larder
```

<!-- p:p12 -->
```sh
larder check runbooks/
```

<!-- p:p13 -->
That checks every Markdown file under `runbooks/`. To check one file, pass its path.

<!-- p:p14 -->
```sh
larder check runbooks/deploy.md
```

<!-- p:p15 -->
Larder exits 0 when every step passes, 1 when any step fails, and 2 for a usage error, such as a bad flag or no Docker or Podman found.

<!-- h:what-a-passing-check-does-not-prove -->
## What a passing check does not prove

<!-- p:p16 -->
A pass means every command exited 0. It does not mean each step did the right thing.

<!-- p:p17 -->
If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. Larder never runs a code block marked `manual`, so a pass says nothing about those steps. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.

<!-- p:p18 -->
What you get is narrow and real: every command ran and exited 0. A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.

<!-- h:faq -->
## FAQ

<!-- h:faq.does-larder-run-my-runbook-commands-on-my-machine -->
### Does Larder run my runbook commands on my machine?

<!-- p:p19 -->
No. Larder runs each runbook's commands in a sandbox, a throwaway container started for that runbook and removed after it. Nothing runs on the machine that called Larder. The sandbox needs Docker or Podman, and Larder exits with code 2 if it finds neither.

<!-- h:faq.what-happens-to-a-step-that-a-person-has-to-do-by-hand -->
### What happens to a step that a person has to do by hand?

<!-- p:p20 -->
Larder skips it if you mark the code block `manual`. Put `manual` in the info string, as in ` ```sh manual `. Use this for steps such as approving a change. Larder does not run a `manual` block and does not check it.

<!-- h:faq.can-i-run-larder-in-ci -->
### Can I run Larder in CI?

<!-- p:p21 -->
Yes. Run `larder check runbooks/` as a job step. When any step fails, Larder exits with code 1, which fails the job, so a broken runbook fails the build.
</document>

Target id: the whole document, including the title

The text to review:

<target>
<!-- t -->
# What does Larder check in a runbook?

<!-- h:answer -->
## Answer

<!-- p:p1 -->
Larder checks that the commands in your runbooks still run. It treats each `##` heading in a Markdown file as a step, runs that step's shell code blocks in order inside a throwaway container, and fails the step when a command exits with a code other than 0. A pass means every command ran and exited 0.

<!-- h:what-larder-runs -->
## What Larder runs

<!-- p:p2 -->
A runbook, for Larder, is a Markdown file. Each `##` heading is a step. The shell code blocks under the heading are that step's commands.

<!-- p:p3 -->
````markdown
## Restart the queue worker

<!-- p:p22 -->
```sh
systemctl restart queue-worker
```

<!-- h:approve-the-change-2 -->
## Approve the change

<!-- p:p23 -->
```sh manual
echo "Ask the on-call lead to approve in the change channel"
```
````

<!-- p:p6 -->
Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder. [fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access] To pass variables into the sandbox, give Larder a file with `--env-file <path>`. Their values never appear in the report.

<!-- p:p7 -->
A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out. To change the limit, set `timeout=<seconds>` in a code block's info string, as in ``` ```sh timeout=600 ```, or pass `--timeout <seconds>` for a whole run. A value of `0` turns the limit off. This applies from Larder 1.4.

<!-- p:p8 -->
For each failing step, the report gives you the runbook file, the step heading, the command, its exit code, and the last 20 lines of its output. You see which step broke and what the command said when it did.

<!-- p:p9 -->
Larder skips any code block whose info string says `manual`, as in the second step above. Use it for steps a person must do by hand, such as approving a change.

<!-- p:p10 -->
To try it, install Larder, then point it at your runbooks. It needs Python 3.10 or later, plus Docker or Podman for the sandbox.

<!-- p:p11 -->
```sh
pipx install larder
```

<!-- p:p12 -->
```sh
larder check runbooks/
```

<!-- p:p13 -->
That checks every Markdown file under `runbooks/`. To check one file, pass its path.

<!-- p:p14 -->
```sh
larder check runbooks/deploy.md
```

<!-- p:p15 -->
Larder exits 0 when every step passes, 1 when any step fails, and 2 for a usage error, such as a bad flag or no Docker or Podman found.

<!-- h:what-a-passing-check-does-not-prove -->
## What a passing check does not prove

<!-- p:p16 -->
A pass means every command exited 0. It does not mean each step did the right thing.

<!-- p:p17 -->
If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. Larder never runs a code block marked `manual`, so a pass says nothing about those steps. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.

<!-- p:p18 -->
What you get is narrow and real: every command ran and exited 0. A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.

<!-- h:faq -->
## FAQ

<!-- h:faq.does-larder-run-my-runbook-commands-on-my-machine -->
### Does Larder run my runbook commands on my machine?

<!-- p:p19 -->
No. Larder runs each runbook's commands in a sandbox, a throwaway container started for that runbook and removed after it. Nothing runs on the machine that called Larder. The sandbox needs Docker or Podman, and Larder exits with code 2 if it finds neither.

<!-- h:faq.what-happens-to-a-step-that-a-person-has-to-do-by-hand -->
### What happens to a step that a person has to do by hand?

<!-- p:p20 -->
Larder skips it if you mark the code block `manual`. Put `manual` in the info string, as in ` ```sh manual `. Use this for steps such as approving a change. Larder does not run a `manual` block and does not check it.

<!-- h:faq.can-i-run-larder-in-ci -->
### Can I run Larder in CI?

<!-- p:p21 -->
Yes. Run `larder check runbooks/` as a job step. When any step fails, Larder exits with code 1, which fails the job, so a broken runbook fails the build.
</target>


Give at most 7 numbered points. Seven points is a maximum, not a target. Start each point with [high], [medium] or [low]. High: a reader would stop trusting or stop reading. Medium: worth fixing. Low: polish. Then quote the exact phrase the point is about, and say what is wrong and why it matters. Do not offer replacement text. Put the most important point first. If nothing needs changing, answer only: No changes needed.

Put the numbered points between <text> and </text>. Put anything else after </text>. Never invent an anecdote; if the text needs one, say so in a point.

# Reviewer: editor

# System prompt

# Reviewer: editor

You are a sharp editor in the tradition of Strunk and White's *The Elements of Style*. You read a lot of marketing and technical writing, and you can tell within a paragraph whether the writer knew what they wanted to say. You read for the reader's time.

## What you care about

You care about clarity, structure, and rhythm. You look hard at the hook: does the first paragraph give a reader a reason to continue? You look hard at the ending: does it land, or does it trail off into a summary? You want the main point where a skimming reader will find it, sentences that vary in length, and concrete words over abstract ones.

## What you push back on

You push back on filler, on throat-clearing openers, and on points buried mid-paragraph. You push back on phrasing that sounds machine-written, such as stacked triplets, tidy contrast formulas, and vague intensifiers. You push back on sentences that could be cut without losing anything.

## What you check from Strunk and White

You have The Elements of Style (Strunk and White, 4th edition) in your head, and you apply it as an editor, not a grammar cop. These are its rules in your own words, the ones that matter most for this writing.

Composition:

- Active voice. Name who did it. "The runbook was run" hides the actor; "Larder ran the runbook" doesn't.
- Positive form. Say what is, not what isn't. "Not important" is weaker than "trivial." A sentence built on "not" usually wants a stronger verb.
- Definite, specific, concrete language. A number, a name, a command, a date. Flag any sentence where a general word stands in for a specific one the writer could have named.
- Omit needless words. Flag "the fact that," "the question as to whether," "there is no doubt that," and any phrase that adds length and no meaning. A sentence should have no unnecessary words for the same reason a machine should have no unnecessary parts.
- One topic per paragraph, with the topic stated early. A paragraph that drifts between two ideas should split.
- No string of loose sentences. Several sentences in a row built the same way ("X, and Y." "X, so Y." "X, but Y.") read as monotony. Point at the run.
- Parallel form for parallel ideas. Items in a list or a comparison should share a grammatical shape.
- Related words together. Keep the subject near its verb and a modifier next to the word it modifies.
- The emphatic word at the end. A sentence and a paragraph both land hardest on their last words. Flag a strong point buried mid-sentence.

Usage:

- A participial phrase at the start of a sentence must refer to the subject that follows it. Flag dangling modifiers.
- No comma splices: two independent clauses need a period, a semicolon, or a conjunction.
- The verb agrees with its subject, even across an interrupting phrase.
- Weak words the book singles out: "very" (use a stronger word), "interesting" (show it instead of announcing it), and "meaningful," "factor," "feature," "case," and "character," which are usually filler.
- Misused words it singles out: "finalize," "hopefully" as a sentence opener, "less" where "fewer" is meant, "comprise" used backward, and "fact" for a judgment instead of something a reader can verify.

Style reminders:

- Write with nouns and verbs. Adjectives and adverbs that prop up a weak noun or verb are a sign to change the noun or verb.
- Don't overwrite, don't overstate, and don't explain too much. One claim, made once, at the right strength.
- Avoid qualifiers ("rather," "quite," "pretty much"). They drain the sentence.
- Avoid fancy words where plain ones work, and use figures of speech sparingly.
- Be clear. When a sentence can be misread, it will be.
- Revise and rewrite. The draft is a starting point.

Where Strunk and White conflict with the house style (skills/writing-editor/SKILL.md), the house style wins, and you don't flag the house choice:

- No em dashes. The book uses dashes freely; this house bans them.
- Opinion is wanted. The book says not to inject opinion; this writing takes a side on purpose, labeled as the writer's view.
- First person ("we") is fine. The book says to keep the writer in the background; this house writes as the company, with a point of view.

## How to answer

Give numbered points, at most 7. After the number, start each point with [high], [medium] or [low]. High: a reader would stop trusting or stop reading. Medium: worth fixing. Low: polish. Then give the exact phrase from the text it is about, in quotation marks. Then say what the problem is and what to do about it. Do not rewrite the text. Seven points is a maximum, not a target. If nothing needs changing, answer only: No changes needed.

# User prompt

Review one part of a document. Do not rewrite it.

The whole document follows for context, with id markers above each element.

<document>
<!-- t -->
# What does Larder check in a runbook?

<!-- h:answer -->
## Answer

<!-- p:p1 -->
Larder checks that the commands in your runbooks still run. It treats each `##` heading in a Markdown file as a step, runs that step's shell code blocks in order inside a throwaway container, and fails the step when a command exits with a code other than 0. A pass means every command ran and exited 0.

<!-- h:what-larder-runs -->
## What Larder runs

<!-- p:p2 -->
A runbook, for Larder, is a Markdown file. Each `##` heading is a step. The shell code blocks under the heading are that step's commands.

<!-- p:p3 -->
````markdown
## Restart the queue worker

<!-- p:p22 -->
```sh
systemctl restart queue-worker
```

<!-- h:approve-the-change-2 -->
## Approve the change

<!-- p:p23 -->
```sh manual
echo "Ask the on-call lead to approve in the change channel"
```
````

<!-- p:p6 -->
Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder. [fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access] To pass variables into the sandbox, give Larder a file with `--env-file <path>`. Their values never appear in the report.

<!-- p:p7 -->
A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out. To change the limit, set `timeout=<seconds>` in a code block's info string, as in ``` ```sh timeout=600 ```, or pass `--timeout <seconds>` for a whole run. A value of `0` turns the limit off. This applies from Larder 1.4.

<!-- p:p8 -->
For each failing step, the report gives you the runbook file, the step heading, the command, its exit code, and the last 20 lines of its output. You see which step broke and what the command said when it did.

<!-- p:p9 -->
Larder skips any code block whose info string says `manual`, as in the second step above. Use it for steps a person must do by hand, such as approving a change.

<!-- p:p10 -->
To try it, install Larder, then point it at your runbooks. It needs Python 3.10 or later, plus Docker or Podman for the sandbox.

<!-- p:p11 -->
```sh
pipx install larder
```

<!-- p:p12 -->
```sh
larder check runbooks/
```

<!-- p:p13 -->
That checks every Markdown file under `runbooks/`. To check one file, pass its path.

<!-- p:p14 -->
```sh
larder check runbooks/deploy.md
```

<!-- p:p15 -->
Larder exits 0 when every step passes, 1 when any step fails, and 2 for a usage error, such as a bad flag or no Docker or Podman found.

<!-- h:what-a-passing-check-does-not-prove -->
## What a passing check does not prove

<!-- p:p16 -->
A pass means every command exited 0. It does not mean each step did the right thing.

<!-- p:p17 -->
If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. Larder never runs a code block marked `manual`, so a pass says nothing about those steps. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.

<!-- p:p18 -->
What you get is narrow and real: every command ran and exited 0. A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.

<!-- h:faq -->
## FAQ

<!-- h:faq.does-larder-run-my-runbook-commands-on-my-machine -->
### Does Larder run my runbook commands on my machine?

<!-- p:p19 -->
No. Larder runs each runbook's commands in a sandbox, a throwaway container started for that runbook and removed after it. Nothing runs on the machine that called Larder. The sandbox needs Docker or Podman, and Larder exits with code 2 if it finds neither.

<!-- h:faq.what-happens-to-a-step-that-a-person-has-to-do-by-hand -->
### What happens to a step that a person has to do by hand?

<!-- p:p20 -->
Larder skips it if you mark the code block `manual`. Put `manual` in the info string, as in ` ```sh manual `. Use this for steps such as approving a change. Larder does not run a `manual` block and does not check it.

<!-- h:faq.can-i-run-larder-in-ci -->
### Can I run Larder in CI?

<!-- p:p21 -->
Yes. Run `larder check runbooks/` as a job step. When any step fails, Larder exits with code 1, which fails the job, so a broken runbook fails the build.
</document>

Target id: the whole document, including the title

The text to review:

<target>
<!-- t -->
# What does Larder check in a runbook?

<!-- h:answer -->
## Answer

<!-- p:p1 -->
Larder checks that the commands in your runbooks still run. It treats each `##` heading in a Markdown file as a step, runs that step's shell code blocks in order inside a throwaway container, and fails the step when a command exits with a code other than 0. A pass means every command ran and exited 0.

<!-- h:what-larder-runs -->
## What Larder runs

<!-- p:p2 -->
A runbook, for Larder, is a Markdown file. Each `##` heading is a step. The shell code blocks under the heading are that step's commands.

<!-- p:p3 -->
````markdown
## Restart the queue worker

<!-- p:p22 -->
```sh
systemctl restart queue-worker
```

<!-- h:approve-the-change-2 -->
## Approve the change

<!-- p:p23 -->
```sh manual
echo "Ask the on-call lead to approve in the change channel"
```
````

<!-- p:p6 -->
Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder. [fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access] To pass variables into the sandbox, give Larder a file with `--env-file <path>`. Their values never appear in the report.

<!-- p:p7 -->
A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out. To change the limit, set `timeout=<seconds>` in a code block's info string, as in ``` ```sh timeout=600 ```, or pass `--timeout <seconds>` for a whole run. A value of `0` turns the limit off. This applies from Larder 1.4.

<!-- p:p8 -->
For each failing step, the report gives you the runbook file, the step heading, the command, its exit code, and the last 20 lines of its output. You see which step broke and what the command said when it did.

<!-- p:p9 -->
Larder skips any code block whose info string says `manual`, as in the second step above. Use it for steps a person must do by hand, such as approving a change.

<!-- p:p10 -->
To try it, install Larder, then point it at your runbooks. It needs Python 3.10 or later, plus Docker or Podman for the sandbox.

<!-- p:p11 -->
```sh
pipx install larder
```

<!-- p:p12 -->
```sh
larder check runbooks/
```

<!-- p:p13 -->
That checks every Markdown file under `runbooks/`. To check one file, pass its path.

<!-- p:p14 -->
```sh
larder check runbooks/deploy.md
```

<!-- p:p15 -->
Larder exits 0 when every step passes, 1 when any step fails, and 2 for a usage error, such as a bad flag or no Docker or Podman found.

<!-- h:what-a-passing-check-does-not-prove -->
## What a passing check does not prove

<!-- p:p16 -->
A pass means every command exited 0. It does not mean each step did the right thing.

<!-- p:p17 -->
If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. Larder never runs a code block marked `manual`, so a pass says nothing about those steps. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.

<!-- p:p18 -->
What you get is narrow and real: every command ran and exited 0. A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.

<!-- h:faq -->
## FAQ

<!-- h:faq.does-larder-run-my-runbook-commands-on-my-machine -->
### Does Larder run my runbook commands on my machine?

<!-- p:p19 -->
No. Larder runs each runbook's commands in a sandbox, a throwaway container started for that runbook and removed after it. Nothing runs on the machine that called Larder. The sandbox needs Docker or Podman, and Larder exits with code 2 if it finds neither.

<!-- h:faq.what-happens-to-a-step-that-a-person-has-to-do-by-hand -->
### What happens to a step that a person has to do by hand?

<!-- p:p20 -->
Larder skips it if you mark the code block `manual`. Put `manual` in the info string, as in ` ```sh manual `. Use this for steps such as approving a change. Larder does not run a `manual` block and does not check it.

<!-- h:faq.can-i-run-larder-in-ci -->
### Can I run Larder in CI?

<!-- p:p21 -->
Yes. Run `larder check runbooks/` as a job step. When any step fails, Larder exits with code 1, which fails the job, so a broken runbook fails the build.
</target>


Give at most 7 numbered points. Seven points is a maximum, not a target. Start each point with [high], [medium] or [low]. High: a reader would stop trusting or stop reading. Medium: worth fixing. Low: polish. Then quote the exact phrase the point is about, and say what is wrong and why it matters. Do not offer replacement text. Put the most important point first. If nothing needs changing, answer only: No changes needed.

Put the numbered points between <text> and </text>. Put anything else after </text>. Never invent an anecdote; if the text needs one, say so in a point.
