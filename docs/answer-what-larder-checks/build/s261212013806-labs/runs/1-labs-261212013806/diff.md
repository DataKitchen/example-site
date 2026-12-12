--- s261212013650-labs/document.md
+++ s261212013806-labs/document.md
@@ -14,28 +14,28 @@
 A runbook, for Larder, is a Markdown file. Each `##` heading is a step. The shell code blocks under the heading are that step's commands.
 
 <!-- p:p3 -->
-```markdown
+````markdown
 ## Restart the queue worker
 
-<!-- p:p4 -->
+<!-- p:p22 -->
 ```sh
 systemctl restart queue-worker
 ```
 
-<!-- h:approve-the-change -->
+<!-- h:approve-the-change-2 -->
 ## Approve the change
 
-<!-- p:p5 -->
+<!-- p:p23 -->
 ```sh manual
 echo "Ask the on-call lead to approve in the change channel"
 ```
-```
+````
 
 <!-- p:p6 -->
-Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder.
+Larder runs each step's commands in order. It does this in a sandbox: a container started for that runbook and removed after it. Nothing runs on the machine that called Larder. [fact needed: what image the sandbox container uses, what files are mounted, and whether it has network access] To pass variables into the sandbox, give Larder a file with `--env-file <path>`. Their values never appear in the report.
 
 <!-- p:p7 -->
-A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out (this default arrived in Larder 1.4).
+A step fails when one of its commands exits with a code other than 0. Larder stops that runbook at the first failing step and moves on to the next runbook. A step that runs longer than 300 seconds also fails, and the report marks it as timed out. To change the limit, set `timeout=<seconds>` in a code block's info string, as in ``` ```sh timeout=600 ```, or pass `--timeout <seconds>` for a whole run. A value of `0` turns the limit off. This applies from Larder 1.4.
 
 <!-- p:p8 -->
 For each failing step, the report gives you the runbook file, the step heading, the command, its exit code, and the last 20 lines of its output. You see which step broke and what the command said when it did.
@@ -71,10 +71,10 @@
 ## What a passing check does not prove
 
 <!-- p:p16 -->
-A passing check proves less than you probably want, so read this part before you rely on it.
+A pass means every command exited 0. It does not mean each step did the right thing.
 
 <!-- p:p17 -->
-Larder does not tell you whether a step that passed did the right thing. If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.
+If your runbook says `systemctl restart queue-worker` and the command exits 0, the step passes, even if restarting that service was never the fix. Larder never runs a code block marked `manual`, so a pass says nothing about those steps. It does not check the prose around your commands, so a stale explanation passes as long as the commands run. And it does not fix runbooks. It reports the broken step and leaves the repair to you.
 
 <!-- p:p18 -->
 What you get is narrow and real: every command ran and exited 0. A renamed service, a deleted script, or a moved config file fails the check before the night you need the runbook.
