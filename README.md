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
dockitchen check-replay                # replay every recorded run with no model
dockitchen library                     # build the Library page of all the documents
```

Then connect a model (`dockitchen doctor` says what is missing), pick the open review points on the release notes,
or draft the brief-only answer page.

## The three documents

| Document | Stage |
|---|---|
| `answer-what-larder-checks` | Published: two review rounds, then a page on the example site |
| `release-notes-larder-1-4` | Mid-review: one review round, with its review points open to pick |
| `answer-run-larder-in-ci` | Brief only: ready to draft |

## What is where

| Path | What it holds |
|---|---|
| `dockitchen.workspace.yaml` | The workspace settings. It names the pack and the site folder. |
| `org/dockitchen-labs/` | The organization pack: the house style (also the writer's voice), three reviewers, the meta-reviewer, the house rules and Larder fact sheet, and the site publisher. See its README. |
| `templates/` | The templates the documents are made from. |
| `docs/` | One folder per document, with its full history. |
| `site/` | The example website, as Markdown pages the publisher writes. |

## Make it yours

The pack is the part to copy. Rename `org/dockitchen-labs/`, edit its `skills/writing-editor/SKILL.md` to make the
house style your own, replace the Larder fact sheet in `templates/_shared/labs.md` with your product's facts, and
point `org:` in `dockitchen.workspace.yaml` at the new folder.

## License

Apache 2.0. See `LICENSE`.
