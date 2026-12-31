# DocKitchen example workspace: DocKitchen Labs

This is a complete [DocKitchen](https://github.com/DataKitchen/dockitchen) workspace for a made-up company,
DocKitchen Labs, and its made-up product, Larder: an open-source command-line tool that runs the commands in a
team's runbooks in a sandbox and reports the steps that fail. Nothing here is about a real company or a real person.

Look around before you run anything. Every document's history is in git and in its `docs/<doc>/` folder: the
brief, each prompt, each draft, each review, the points that were picked and the publish. `dockitchen check-replay`
replays all of it with no model and no API key.

## Try it

```sh
dockitchen clone example-site          # into ~/example-site
cd ~/example-site
dockitchen doctor                      # git, the version this workspace needs, the settings
dockitchen status <doc>                # a document's steps and what is current
dockitchen trust approve org/dockitchen-labs/skills/writing-editor/check.py   # read it, then answer y
dockitchen check-replay                # replay every recorded run with no model
dockitchen library                     # build the Library page of all the documents
```

The example has a check script of its own, and code asks before it runs. Read it and approve it with the
`dockitchen trust approve` line above. Until you do, `dockitchen check-replay` reports differences and says
`unapproved code`.

Then connect a model (`dockitchen doctor` says what is missing), pick the open review points on the release notes,
or draft the brief-only answer page.

## The three documents

| Document | Stage |
|---|---|
| `answer-what-larder-checks` | Published: two review rounds, then a page on the example site |
| `release-notes-larder-1-4` | Mid-review: one review round, with its review points open to pick |
| `answer-run-larder-in-ci` | Brief only: ready to draft |

## How these documents were made

`tools/record.sh` made all three, from the briefs in `tools/briefs/` (one YAML file of template inputs per
document), with one commit per action. It ran these commands and made 16 model calls in all:

| Document | Commands | Model calls |
|---|---|---|
| `answer-what-larder-checks` | `new --template answer-page --inputs-file`, `add draft`, `run` (the draft, review round 1, the meta-review and its apply step), `add review --after <apply step> --reviewers ...`, `run` (round 2), `add publish --publisher site_page --set section=answers --set slug=what-does-larder-check --set date=2026-12-12`, `publish` | 6 + 5 = 11 |
| `release-notes-larder-1-4` | `new --template release-notes --inputs-file`, `add draft`, `run` (the draft and review round 1; the template's meta-review is off), `meta-review` (the picks are written to `meta/`, not applied) | 4 + 1 = 5 |
| `answer-run-larder-in-ci` | `new --template answer-page --inputs-file` | 0 |

The answer's publish step was recorded with `--publisher site_page`, a publisher the pack had then. The pack now
uses the product's `website` destination, and `record.sh` says `--publisher website`; the recorded step is left as it
was, because nothing is re-recorded and a replay never runs a publish step. The page on the site now comes from a
later publish through the pack's `labs-site` destination (see "Publishing" below), which adds its `description`.

## Template tests

Each template has a test case made from a recorded document: `templates/<template>/tests/<doc>/` holds the inputs and
the approved output. `dockitchen test --all` checks every case with no model: the case's inputs must still fit the
template and the approved output must still have the shape the template asks for. A template change that breaks
either fails the test, so `ci.yml` runs the tests on every push and pull request, on Linux, macOS and Windows.

```sh
dockitchen test --all                  # 2 cases, 0 failed
dockitchen site check                  # each page on the site matches its document's published version
```

## Publishing

`labs-site` runs from the publish queue. Anyone can ask for a page; the publish workflow makes it:

```sh
dockitchen publish-queue request answer-what-larder-checks labs-site --by labs --set slug=what-does-larder-check
git add docs && git commit -m "Request: publish answer-what-larder-checks" && git push
```

`.github/workflows/publish.yml` runs when a push adds a request, once a day, and by hand. It runs
`dockitchen publish --pending` through the DocKitchen Action, which writes the page into `site/`, records the result
in the request file and pushes one commit per request (`Publish <doc> step <id>, requested by <who>`).

The two templates are in `templates/`. `answer-page` extends the pack's `answer-base`; `release-notes` stands
alone. `dockitchen template show <name>` prints what each one asks for and costs.

To try the script without a model, clone this repo into a folder under `$TMPDIR` (or `/tmp`) and run it there
with the fake backend: `tools/record.sh --fake tools/fake-answers.json`. The file is a JSON list of canned
answers, in call order, written from the Larder fact sheet. The script stops before a step that would take it past
25 model calls, and with `--fake` a `claude` on PATH only refuses, so nothing reaches a real model.

## What is where

| Path | What it holds |
|---|---|
| `dockitchen.workspace.yaml` | The workspace settings. It names the pack and the site folder. |
| `org/dockitchen-labs/` | The organization pack: the house style (also the writer's voice), three reviewers, the meta-reviewer, the house rules and Larder fact sheet, and the website destination's settings. See its README. |
| `templates/` | The templates the documents are made from. |
| `tools/` | `record.sh`, which made the documents, and the briefs it made them from. |
| `docs/` | One folder per document, with its full history. |
| `site/` | The example website, as Markdown pages the `website` destination writes; `dockitchen site build` turns them into the site. |
| `team-workspace/` | A second workspace that shares the pack by git instead of by folder. See below. |

## A second workspace that pins the pack

A company's other teams don't copy the pack into their repos. They pin its own git repo by commit.
`team-workspace/` shows how: its `dockitchen.workspace.yaml` names
[DataKitchen/example-org](https://github.com/DataKitchen/example-org), a standalone copy of `org/dockitchen-labs/`,
with `org: {name: dockitchen-labs, repo: ..., rev: <commit>}`. Its one template, `faq-page`, extends the pack's
`answer-base` and adds one rule.

```sh
dockitchen --workspace team-workspace org fetch          # check the pinned commit out into ~/.cache/dockitchen
dockitchen --workspace team-workspace doctor             # org dockitchen-labs @ <commit> ok
dockitchen --workspace team-workspace template show faq-page
```

A pack change goes one way: edit `org/dockitchen-labs/`, run `tools/sync_example_org.sh` to copy it to example-org
and commit it there (it prints the new commit), push example-org, then run `dockitchen org update --rev <commit>` in
`team-workspace/` to pin it. CI's `same-pack` job fetches the pinned commit and fails when it differs from
`org/dockitchen-labs/`.

## Make it yours

The pack is the part to copy. Rename `org/dockitchen-labs/`, edit its `skills/writing-editor/SKILL.md` to make the
house style your own, replace the Larder fact sheet in `templates/_shared/labs.md` with your product's facts, and
point `org:` in `dockitchen.workspace.yaml` at the new folder.

## License

Apache 2.0. See `LICENSE`.
