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