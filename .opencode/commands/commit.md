---
description: Review, commit, and rebase project changes
---

Review the staged and unstaged diff and inspect untracked project files. Then stage
the project changes and commit them using the following exact commit message:

$ARGUMENTS

If the message is empty, ask for one before committing. After a successful commit,
run `git pull --rebase origin main`. Stop and report any errors or rebase conflicts;
do not discard changes or resolve conflicts without guidance.
