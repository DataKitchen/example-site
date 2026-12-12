--- seed/document.md
+++ s261212014006-labs/document.md
@@ -0,0 +1,81 @@
+<!-- t -->
+# Larder 1.4
+
+<!-- p:p1 -->
+Larder 1.4 lets you check only the runbooks a pull request touched, writes a JUnit report your CI can show, and puts a 300-second limit on every step. It was released on 2026-12-10.
+
+<!-- h:highlights -->
+## Highlights
+
+<!-- h:highlights.check-only-the-runbooks-that-changed -->
+### Check only the runbooks that changed
+
+<!-- p:p2 -->
+`larder check --changed` checks only the runbooks that changed since the main branch. It compares with `origin/main` by default. In CI, this turns a full run into a run of the files a pull request touched.
+
+<!-- p:p3 -->
+```sh
+larder check --changed
+```
+
+<!-- p:p4 -->
+To compare with a different ref, add `--base`:
+
+<!-- p:p5 -->
+```sh
+larder check --changed --base <ref>
+```
+
+<!-- h:highlights.junit-xml-report -->
+### JUnit XML report
+
+<!-- p:p6 -->
+`--format junit` writes the results as a JUnit XML report. Most CI systems show that format as a test report. Larder writes it to `larder-report.xml`, or to the path you give with `--output`. The default format is still plain text.
+
+<!-- p:p7 -->
+```sh
+larder check --format junit runbooks/
+```
+
+<!-- h:highlights.step-timeouts -->
+### Step timeouts
+
+<!-- p:p8 -->
+A step that hangs no longer hangs your run. Every step now has a default timeout of 300 seconds. A step that runs longer fails and is reported as timed out.
+
+<!-- p:p9 -->
+To give one step more time, set `timeout=<seconds>` in the info string of its code block, for example `sh timeout=600`. To set the limit for a whole run, use `--timeout`. A value of `0` turns the limit off.
+
+<!-- p:p10 -->
+```sh
+larder check --timeout 600 runbooks/
+```
+
+<!-- h:highlights.pass-variables-into-the-sandbox -->
+### Pass variables into the sandbox
+
+<!-- p:p11 -->
+`--env-file` passes the variables in a file into the sandbox. Their values never appear in the report.
+
+<!-- p:p12 -->
+```sh
+larder check --env-file <path> runbooks/
+```
+
+<!-- h:highlights.fixed-output-without-a-trailing-newline -->
+### Fixed: output without a trailing newline
+
+<!-- p:p13 -->
+When a command's output did not end with a newline, its last line ran into the next line of the report. Each report line now stays on its own line.
+
+<!-- h:upgrade -->
+## Upgrade
+
+<!-- p:p14 -->
+```sh
+pipx upgrade larder
+```
+
+<!-- p:p15 -->
+- **Slow steps now fail.** Before 1.4 a step had no timeout. A step that takes longer than 300 seconds now fails. Set `timeout=` on its code block, or run with `--timeout 0` to turn the default off.
+- **Python 3.10 or later.** Larder 1.4 needs Python 3.10 or later. Larder 1.3 ran on Python 3.9, so check the machines and CI images that run Larder, and move any that are on 3.9 before you upgrade.
