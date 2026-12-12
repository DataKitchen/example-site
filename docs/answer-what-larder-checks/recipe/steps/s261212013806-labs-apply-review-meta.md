---
id: s261212013806-labs
after: s261212013650-labs
action: apply-review
scope: document
persona: writers/writing-editor
model: claude-sonnet-5-5
from_review: s261212013650-labs
meta_review: s261212013650-labs
by: labs
---
Points the meta-reviewer picked from s261212013650-labs (writing/answer-what-larder-checks/meta/s261212013650-labs.md):

1. [editor 1, technical 5] The runbook example in p3 to p5 ("```markdown" wrapping the "```sh" blocks) uses a three-backtick outer fence around three-backtick inner fences. The first inner fence closes the outer block, so "## Approve the change" renders as a real page heading and a stray fence is left behind. p9's "as in the second step above" points at this broken example. Use a four-backtick (or longer) outer fence around the whole example so it renders as one block a reader can copy, then check the rendering.
2. [editor 2, technical 6] "A pass means every command ran and exited 0." (Answer, repeated in p18 as "every command ran and exited 0"). The brief requires this sentence, so keep it. But a reader who relies on the check is never told that `manual` blocks are skipped. In the "What a passing check does not prove" section, add one plain sentence: Larder never runs a code block marked `manual`, so a pass says nothing about those steps.
3. [editor 3, technical 3, business 7] "A step that runs longer than 300 seconds also fails, and the report marks it as timed out (this default arrived in Larder 1.4)." The page calls 300 seconds a "default" but never says how to change it, and the version note is history the reader cannot act on. Replace the parenthetical with how to change the limit, using the fact sheet: set `timeout=<seconds>` in a code block's info string (for example ` ```sh timeout=600 `), or pass `--timeout <seconds>` for a whole run, where `0` turns the limit off. If you keep a version note, make it one short line: this applies from Larder 1.4.
4. [technical 1] "A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook." The page never says what the sandbox contains: which image, what is mounted, whether there is network access. Without that, a reader cannot tell whether the `systemctl restart queue-worker` example would pass or fail in a throwaway container. In p6, after the sandbox sentence, add a slot `[fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access]`. Add the one fact the sheet does give: `--env-file <path>` passes the variables in a file into the sandbox, and their values never appear in the report. Do not invent the rest.
5. [editor 4] "A passing check proves less than you probably want, so read this part before you rely on it." (p16) This sentence announces the point instead of making it. Cut it and open the section with the limit itself, for example: "A pass means every command exited 0. It does not mean each step did the right thing."