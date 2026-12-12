--- s261212013828-labs/document.md
+++ s261212013948-labs/document.md
@@ -32,10 +32,10 @@
 ````
 
 <!-- p:p6 -->
-Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder. [fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access] To pass variables into the sandbox, give Larder a file with `--env-file <path>`. Their values never appear in the report.
+Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder.
 
 <!-- p:p7 -->
-A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out. To change the limit, set `timeout=<seconds>` in a code block's info string, as in ``` ```sh timeout=600 ```, or pass `--timeout <seconds>` for a whole run. A value of `0` turns the limit off. This applies from Larder 1.4.
+A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out. To change the limit, set `timeout=<seconds>` in a code block's info string, as in ``` ```sh timeout=600 ```, or pass `--timeout <seconds>` for a whole run. A value of `0` turns the limit off. The 300-second default, `timeout=` and `--timeout` arrived in Larder 1.4. Before 1.4 a step had no timeout.
 
 <!-- p:p8 -->
 For each failing step, the report gives you the runbook file, the step heading, the command, its exit code, and the last 20 lines of its output. You see which step broke and what the command said when it did.
@@ -76,8 +76,11 @@
 <!-- p:p17 -->
 If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. Larder never runs a code block marked `manual`, so a pass says nothing about those steps. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.
 
+<!-- p:p24 -->
+Larder stops a runbook at its first failing step, so it never runs the steps after it. Fix that step, and a later broken step can show up on the next run.
+
 <!-- p:p18 -->
-What you get is narrow and real: every command ran and exited 0. A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.
+What you get is narrow and real: a pass means every command ran in the sandbox and exited 0.
 
 <!-- h:faq -->
 ## FAQ
