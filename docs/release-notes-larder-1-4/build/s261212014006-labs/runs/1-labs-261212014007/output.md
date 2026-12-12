<text>
# Larder 1.4

Larder 1.4 lets you check only the runbooks a pull request touched, writes a JUnit report your CI can show, and puts a 300-second limit on every step. It was released on 2026-12-10.

## Highlights

### Check only the runbooks that changed

`larder check --changed` checks only the runbooks that changed since the main branch. It compares with `origin/main` by default. In CI, this turns a full run into a run of the files a pull request touched.

```sh
larder check --changed
```

To compare with a different ref, add `--base`:

```sh
larder check --changed --base <ref>
```

### JUnit XML report

`--format junit` writes the results as a JUnit XML report. Most CI systems show that format as a test report. Larder writes it to `larder-report.xml`, or to the path you give with `--output`. The default format is still plain text.

```sh
larder check --format junit runbooks/
```

### Step timeouts

A step that hangs no longer hangs your run. Every step now has a default timeout of 300 seconds. A step that runs longer fails and is reported as timed out.

To give one step more time, set `timeout=<seconds>` in the info string of its code block, for example `sh timeout=600`. To set the limit for a whole run, use `--timeout`. A value of `0` turns the limit off.

```sh
larder check --timeout 600 runbooks/
```

### Pass variables into the sandbox

`--env-file` passes the variables in a file into the sandbox. Their values never appear in the report.

```sh
larder check --env-file <path> runbooks/
```

### Fixed: output without a trailing newline

When a command's output did not end with a newline, its last line ran into the next line of the report. Each report line now stays on its own line.

## Upgrade

```sh
pipx upgrade larder
```

- **Slow steps now fail.** Before 1.4 a step had no timeout. A step that takes longer than 300 seconds now fails. Set `timeout=` on its code block, or run with `--timeout 0` to turn the default off.
- **Python 3.10 or later.** Larder 1.4 needs Python 3.10 or later. Larder 1.3 ran on Python 3.9, so check the machines and CI images that run Larder, and move any that are on 3.9 before you upgrade.
</text>

**Change report**

- Wrote the document from the brief and fact sheet only. No previous draft, so no markers were copied.
- The opening sentence names Larder 1.4 and says what the release is for. The release date sits in the second sentence.
- Highlights lead with what a team already running Larder gets. Each flag has a command in a code block. The `<ref>` and `<path>` values are placeholders, since the sources give no example values.
- The sources do not say whether `--changed` takes a path argument, so those examples leave `runbooks/` off. If it does, tell me and I'll add it.
- No stories, customers, or numbers were added beyond the 300-second default and the Python versions from the brief.

No story slots needed for release notes.