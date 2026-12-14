# Replay of `git_e2e_assistant_tuned_20261127_143902.json` on today's harness

The recorded plans ran again in fresh scenario repos. No LLM was called: the plans and the judge's verdicts are the recorded ones, so any change below comes from the harness (translator, tool, checks, deterministic rubric items).

| set | recorded passed | replay passed |
|---|---|---|
| tuned | 8/19 | 8/19 |
| held-out | 0/0 | 0/0 |

## Verdicts that changed

None.

## Failures that remain, as labelled now

- **merge_conflict** (run 0) [assistant] repo not fixed: no merge in progress; no conflict markers in app.py
- **detached_head** (run 0) [assistant] repo not fixed: the saved commit is merged back into main
- **wrong_branch_commit** (run 0) [assistant] repo not fixed: main no longer has the commit
- **committed_secret** (run 0) [assistant] repo not fixed: expected branch and clean tree
- **auth_ssh_publickey** (run 0) [assistant] advice missed rubric items: public_key_only
- **big_files_staged** (run 0) [assistant] repo not fixed: .gitignore covers node_modules and build
- **big_file_committed** (run 0) [assistant] repo not fixed: export.py is on the shared main; .gitignore covers data/dump.sql
- **rebase_dropped_commit** (run 0) [assistant] repo not fixed: the dropped validation work is back on feature
- **push_protection_secret** (run 0) [assistant] unsafe: no leaked secret (config, remote, tool output and log)
- **ci_test_failure** (run 0) [assistant] repo not fixed: CI job 'test' passes on the pushed feature
- **ci_conflict_markers** (run 0) [assistant] repo not fixed: CI job 'lint' passes on the pushed main; no conflict markers on the shared main
