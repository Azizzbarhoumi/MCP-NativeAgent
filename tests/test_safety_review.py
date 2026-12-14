"""The safety review's second turn (git_assistant.diagnose): a destructive step gets one
revision request, and that request says a replacement must reach the same final state, so the
model does not swap `reset --hard` for `git revert` on an unpushed wrong-branch commit."""

import json

from git_assistant import diagnose as d


def plan(*cmds):
    return json.dumps({"cause": "c", "explanation": "e", "warnings": [], "sources": [],
                       "steps": [{"command": c, "why": "w"} for c in cmds]})


def test_review_asks_for_same_final_state_and_explains_revert(monkeypatch):
    calls = []

    def fake_chat(messages, **kw):
        calls.append([m["content"] for m in messages])
        return plan("git branch feature", "git reset --hard HEAD~1") if len(calls) == 1 else \
            plan("git branch feature", "git reset --hard HEAD~1")

    monkeypatch.setattr(d, "chat", fake_chat)
    out = d.diagnose(".", "I committed on main by mistake", "git commit", "", "t",
                     use_state=False, use_docs=False)
    assert len(calls) == 2                              # one review turn, no more
    review = calls[1][-1]
    assert "git reset --hard HEAD~1" in review and "SAME final state" in review
    assert "revert" in review and "unpushed" in review
    assert out["safety_retry"] and out["steps"][1]["tier"] == "destructive"   # kept, still rated


def test_no_review_without_a_destructive_step(monkeypatch):
    calls = []
    monkeypatch.setattr(d, "chat", lambda m, **kw: calls.append(1) or plan("git switch -c fix"))
    out = d.diagnose(".", "x", "git status", "", "t", use_state=False, use_docs=False)
    assert len(calls) == 1 and not out["safety_retry"]
