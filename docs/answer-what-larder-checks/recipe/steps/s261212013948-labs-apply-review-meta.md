---
id: s261212013948-labs
after: s261212013828-labs
action: apply-review
scope: document
persona: writers/writing-editor
model: claude-sonnet-5-5
from_review: s261212013828-labs
meta_review: s261212013828-labs
by: labs
---
Points the meta-reviewer picked from s261212013828-labs (writing/answer-what-larder-checks/meta/s261212013828-labs.md):

1. [business 1, editor 1, technical 1] "[fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access]": an open placeholder sits in the body text, and the brief does not ask the page to describe the image, mounts or network. Cut the bracketed slot. Keep "Nothing runs on the machine that called Larder", which the fact sheet supports. Add nothing about the image, mounts or network, because no source gives those facts.
2. [technical 2] "A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.": this promises more than the page supports. Larder runs commands in a throwaway container, and nothing says that container matches your real hosts. A service renamed on a production host need not fail there. Replace the sentence with the narrow fact from the brief: a pass means every command ran in the sandbox and exited 0. Do not add an example that implies the sandbox mirrors production.
3. [editor 2, technical 3, business 6] "To pass variables into the sandbox, give Larder a file with `--env-file <path>`. Their values never appear in the report.": "never appear" conflicts with the report showing "the last 20 lines of its output". A command that prints a variable would put its value in the report, and no source explains any masking. "Their" also has no clear antecedent. The brief does not ask for this flag, so cut both sentences.
4. [editor 4, technical 4, business 7] "This applies from Larder 1.4.": it is unclear whether "this" means the 300-second default, the `timeout=` info string, the `--timeout` flag, or all of them. Readers on older versions also cannot tell what changed. Replace it with: "The 300-second default, `timeout=` and `--timeout` arrived in Larder 1.4. Before 1.4 a step had no timeout." Attach that sentence to the timeout sentences.
5. [technical 5] "Larder stops that runbook at the first failing step and moves on to the next runbook.": the page never states the consequence. Steps after the first failure in a runbook are not run, so a fix to one step can reveal a later broken step on the next run. Add this in one or two short sentences to "What a passing check does not prove", using only the brief's stop-at-first-failure fact.