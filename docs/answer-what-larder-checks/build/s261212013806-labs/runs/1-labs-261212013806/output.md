<text>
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

```sh
systemctl restart queue-worker
```

## Approve the change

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
</text>

**Applied**

1. Fence fix: the example now sits in one four-backtick `markdown` fence, so it renders as a single copyable block. Because the old p4, `approve-the-change` heading, and p5 were fragments of that broken example, they no longer exist as separate elements. Their marker lines are dropped and their content lives inside p3.
2. Manual blocks: kept the Answer sentence as the brief requires. Added to p17: "Larder never runs a code block marked `manual`, so a pass says nothing about those steps."
3. Timeout: replaced the parenthetical with `timeout=<seconds>` in the info string, `--timeout <seconds>` for a whole run, and `0` to turn the limit off. Left a one-line version note, "This applies from Larder 1.4."
4. Sandbox contents: added the bracketed slot to p6, plus the `--env-file <path>` fact and the note that values never appear in the report.
5. p16: cut the announcing sentence and opened with "A pass means every command exited 0. It does not mean each step did the right thing." The new opener repeated the first sentence of p17, so I removed that sentence from p17 to avoid the duplicate.

**Could not apply**

None fully. Point 4 is only partly filled: I need the real facts for the slot.

**Needed from you**

- The sandbox image, what is mounted (is the runbook's repository available inside?), and whether the container has network access. Until then the `systemctl restart queue-worker` example has an unanswered question: would it pass or fail in the container?