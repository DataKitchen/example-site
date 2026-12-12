<text>
# What does Larder check in a runbook?

## Answer

Larder checks that the commands in your runbooks still run. It treats each `##` heading in a Markdown file as a step, runs that step's shell code blocks in order inside a throwaway container, and fails the step when a command exits with a code other than 0. A pass means every command ran and exited 0.

## What Larder runs

A runbook, for Larder, is a Markdown file. Each `##` heading is a step. The shell code blocks under the heading are that step's commands.

```markdown
## Restart the queue worker

```sh
systemctl restart queue-worker
```

## Approve the change

```sh manual
echo "Ask the on-call lead to approve in the change channel"
```
```

Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder.

A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out (this default arrived in Larder 1.4).

For each failing step, the report gives you the runbook file, the step heading, the command, its exit code, and the last 20 lines of its output. You see which step broke and what the command said when it did.

Larder skips any code block whose info string says `manual`, as in the second step above. Use it for steps a person must do by hand, such as approving a change.

To try it, install Larder, then point it at your runbooks. It needs Python 3.10 or later, plus Docker or Podman for the sandbox.

```sh
pipx install larder
```

```sh
larder check runbooks/
```

That checks every Markdown file under `runbooks/`. To check one file, pass its path.

```sh
larder check runbooks/deploy.md
```

Larder exits 0 when every step passes, 1 when any step fails, and 2 for a usage error, such as a bad flag or no Docker or Podman found.

## What a passing check does not prove

A passing check proves less than you probably want, so read this part before you rely on it.

Larder does not tell you whether a step that passed did the right thing. If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.

What you get is narrow and real: every command ran and exited 0. A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.

## FAQ

### Does Larder run my runbook commands on my machine?

No. Larder runs each runbook's commands in a sandbox, a throwaway container started for that runbook and removed after it. Nothing runs on the machine that called Larder. The sandbox needs Docker or Podman, and Larder exits with code 2 if it finds neither.

### What happens to a step that a person has to do by hand?

Larder skips it if you mark the code block `manual`. Put `manual` in the info string, as in ` ```sh manual `. Use this for steps such as approving a change. Larder does not run a `manual` block and does not check it.

### Can I run Larder in CI?

Yes. Run `larder check runbooks/` as a job step. When any step fails, Larder exits with code 1, which fails the job, so a broken runbook fails the build.
</text>

Change report:

- No previous draft existed, so no markers were copied.
- The Answer paragraph is 57 words and opens with "Larder checks".
- All facts come from the brief and the Larder fact sheet. The 300-second step timeout (Larder 1.4) comes from the fact sheet, not the brief. Cut it if you want the page to stay version-neutral.
- The page has no anecdote and no slots. If you want a failure story near the top, such as a runbook that went stale, send me the real details: roughly when, which step, and what broke. I won't invent one.