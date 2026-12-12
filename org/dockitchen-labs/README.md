# The DocKitchen Labs organization pack

An organization pack holds what every workspace of one company shares: the writing voice, the reviewers, the
judge that picks review points, the shared parts of templates and the publishers. A workspace names it with one key
in `dockitchen.workspace.yaml`:

```yaml
org: {name: dockitchen-labs, path: org/dockitchen-labs}
```

The workspace file wins over the pack file, and a workspace's own template, persona or destination file wins over
the pack's file of the same name.

## What is in it

| Path | What it is |
|---|---|
| `dockitchen.org.yaml` | The pack settings: the default voice and meta-reviewer, the Library title, the labels the pages show, the publisher. |
| `skills/writing-editor/SKILL.md` | The house style, as an Agent Skill. It is also the writer's voice: `defaults.voice: writers/writing-editor` resolves to this file. |
| `skills/writing-editor/check.py` | The mechanical half of the house style: em dashes, banned words, AI sentence shapes, hedges and sentence-length stats. It reads its ban list out of `SKILL.md`. |
| `personas/reviewers/business-reader.md` | Does the text say why this matters, what it costs and what to do next? |
| `personas/reviewers/technical-reader.md` | Is the text accurate, specific and complete enough to act on? |
| `personas/reviewers/editor.md` | A line editor in the tradition of Strunk and White's *The Elements of Style*. Where the book and the house style disagree, the house style wins. |
| `personas/judges/meta-reviewer.md` | Reads the three reviews and picks the points worth applying. |
| `templates/_shared/labs.md` | The house rules and the Larder fact sheet. Every template includes it, and drafts may use no other facts. |
| `publishers/site_page.py` | Writes a published document to `site/<section>/<slug>.md`. |

## Check copy against the house style

```sh
python3 org/dockitchen-labs/skills/writing-editor/check.py draft.md
```

Exit 1 means a hard rule failed. Words that are only sometimes wrong are listed under JUDGMENT for a person to
decide.

## Make it your own

Copy this folder and rename it, then set `name:` in `dockitchen.org.yaml` and `org:` in your workspace file to the
new name. Edit `skills/writing-editor/SKILL.md`: keep the rules you agree with and swap the Larder examples for
your own. Replace `templates/_shared/labs.md` with your product's facts and your house rules, and rename it to
match `include_labels`. The reviewers and the meta-reviewer are generic; edit them when your readers differ.
