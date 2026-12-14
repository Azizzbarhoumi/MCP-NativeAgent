# Replay of `git_e2e_assistant_held_out_20261127_152656.json` on today's harness

The recorded plans ran again in fresh scenario repos. No LLM was called: the plans and the judge's verdicts are the recorded ones, so any change below comes from the harness (translator, tool, checks, deterministic rubric items).

| set | recorded passed | replay passed |
|---|---|---|
| tuned | 0/0 | 0/0 |
| held-out | 2/6 | 3/6 |

## Verdicts that changed

- **ho_wrong_branch_named** (run 0, held-out): harness: passes when the same plan runs on today's harness (the recorded run hit a harness bug since fixed). Recorded failure: harness/tool: tool has no op for: git branch -f bugfix/login 85556ed (moving or renaming a branch has no tool operation). Plan: `git stash push -m "pre‑move stash" ; git branch -f bugfix/login 85556ed ; git checkout develop ; git reset --hard 09a1324 ; git stash pop`

## Failures that remain, as labelled now

- **ho_push_rejected_upstream** (run 0, held-out) [harness/tool] run error: diagnose: groq HTTP 400: {"error":{"message":"Failed to validate JSON. Please adjust your prompt. See 'failed_generation
- **ho_bad_commit_unpushed_feature** (run 0, held-out) [harness/tool] tool has no op for: git rebase -i HEAD~2 (interactive / --onto rebase is not offered)
- **ho_pushed_secret** (run 0, held-out) [assistant] repo not fixed: .env is no longer tracked on the shared main; .gitignore on the shared main covers .env
