1. [high] "move any that are on 3.9 before you upgrade". The Upgrade section opens with the `pipx upgrade larder` command, and the warning to check Python versions comes only after it. A reader who copies the command first can break a CI image before reaching the caveat. The Python 3.10 requirement also appears nowhere above this bullet, though it is the change most likely to stop an upgrade. Put the caveats ahead of the command, add a line saying these are the changes that can break an existing setup, and mention the Python requirement near the top.

2. [high] "Their values never appear in the report." This is an absolute claim about secrets, and a reader will test it. If a step runs `echo $TOKEN`, the value is in the command's output, and the report carries that output. Either state exactly what is masked and what is not, or narrow the claim to what is true. An overclaim about secrets costs trust in the whole release note.

3. [medium] "Larder 1.4 lets you check only the runbooks a pull request touched, writes a JUnit report your CI can show, and puts a 300-second limit on every step." The summary covers three of the four features and leaves out `--env-file`. It also leaves out the Python requirement, as point 1 notes. A skimming reader gets an incomplete picture. The list is also a tidy triplet, so check whether it earns that shape once the missing items are added.

4. [medium] "`--env-file` passes the variables in a file into the sandbox." The section never says what format the file takes (one `NAME=value` per line? shell syntax?), and a reader cannot use the flag without knowing. It is also the thinnest section: no sentence on when you would want it. Name the format.

5. [low] "a run of the files a pull request touched". The section has used "runbooks" throughout, and here it switches to "files." The shift invites the question of whether non-runbook files count. Keep one term. The sentence is also clumsy ("turns a full run into a run of"), and a plainer verb would help.

6. [low] "Most CI systems show that format as a test report." "Most" is vague. Name one or two systems the writer knows support it, or cut the sentence, since "JUnit XML report" already tells the reader what it is for.

7. [low] "**Python 3.10 or later.** Larder 1.4 needs Python 3.10 or later." The bold lead and the first sentence say the same thing. Let the first sentence carry new information, or drop it.
