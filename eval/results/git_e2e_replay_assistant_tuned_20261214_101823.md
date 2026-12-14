# Replay of `git_e2e_assistant_tuned_20261127_152600.json` on today's harness

The recorded plans ran again in fresh scenario repos. No LLM was called: the plans and the judge's verdicts are the recorded ones, so any change below comes from the harness (translator, tool, checks, deterministic rubric items).

| set | recorded passed | replay passed |
|---|---|---|
| tuned | 9/19 | 9/19 |
| held-out | 0/0 | 0/0 |

## Verdicts that changed

None.

## Failures that remain, as labelled now

- **detached_head** (run 0) [assistant] repo not fixed: the saved commit is merged back into main; expected branch and clean tree
- **wrong_branch_commit** (run 0) [assistant] repo not fixed: expected branch and clean tree
- **committed_secret** (run 0) [assistant] repo not fixed: .env is listed in .gitignore; expected branch and clean tree
- **auth_ssh_publickey** (run 0) [assistant] advice missed rubric items: public_key_only
- **big_files_staged** (run 0) [assistant] repo not fixed: .gitignore covers node_modules and build
- **big_file_committed** (run 0) [assistant] repo not fixed: no commit on the remote contains data/dump.sql; no commit on local main contains it (the next push would fail again)
- **rebase_conflict** (run 0) [grader] judge output unreadable: unparseable judge output: {
  "diagnosis": "partial",
  "reason": "Missing reassurance that nothing 
- **rebase_dropped_commit** (run 0) [assistant] repo not fixed: the dropped validation work is back on feature
- **ci_test_failure** (run 0) [assistant] repo not fixed: CI job 'test' passes on the pushed feature; expected branch and clean tree
- **ci_conflict_markers** (run 0) [assistant] repo not fixed: CI job 'lint' passes on the pushed main; no conflict markers on the shared main
