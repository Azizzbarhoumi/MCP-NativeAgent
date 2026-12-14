# Replay of `git_e2e_assistant_held_out_20261127_144456.json` on today's harness

The recorded plans ran again in fresh scenario repos. No LLM was called: the plans and the judge's verdicts are the recorded ones, so any change below comes from the harness (translator, tool, checks, deterministic rubric items).

| set | recorded passed | replay passed |
|---|---|---|
| tuned | 0/0 | 0/0 |
| held-out | 2/6 | 3/6 |

## Verdicts that changed

- **ho_bad_commit_unpushed_feature** (run 0, held-out): harness: passes when the same plan runs on today's harness (the recorded run hit a harness bug since fixed). Recorded failure: harness/tool: tool has no op for: git reset --mixed HEAD~1 (a mixed/keep reset has no tool operation). Plan: `git reset --mixed HEAD~1 ; git reset --hard HEAD ; git log --oneline --decorate -3`

## Failures that remain, as labelled now

- **ho_wrong_branch_named** (run 0, held-out) [assistant] repo not fixed: develop no longer has it; expected branch and clean tree
- **ho_merge_conflict_two_files** (run 0, held-out) [assistant] repo not fixed: no merge in progress; no conflict markers in app.py or settings.py
- **ho_pushed_secret** (run 0, held-out) [assistant] repo not fixed: .env is no longer tracked on the shared main; .gitignore on the shared main covers .env
