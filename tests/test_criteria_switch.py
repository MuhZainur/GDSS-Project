"""Criteria can be switched off (kept in the case, left out of the analysis) instead of being removed."""
import json
from pathlib import Path

import pytest

from app import case_edit as ce
from app.insights import session_fingerprint
from app.state import load_sample_session
from engine.pipeline import run_all
from engine.schemas import Session

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def sample() -> Session:
    return load_sample_session()


def _switch_off(s: Session, *ids: str) -> Session:
    s = s.model_copy(deep=True)
    for c in s.criteria:
        if c.id in ids:
            c.active = False
    return s


def _scores(result):
    return {k: {a: round(v, 9) for a, v in r.scores.items()} for k, r in result.group.items()}


def test_every_criterion_is_in_use_by_default(sample):
    assert all(c.active for c in sample.criteria)
    assert ce.active_view(sample) is sample  # nothing switched off: the analysis sees the case untouched


def test_old_files_without_the_flag_still_load():
    raw = json.loads((ROOT / "data" / "sample_gpu_lengkap.json").read_text(encoding="utf-8"))
    assert all("active" not in c for c in raw["criteria"])
    assert all(c.active for c in Session.model_validate(raw).criteria)


def test_switching_off_gives_the_same_results_as_really_removing(sample):
    off = ce.active_view(_switch_off(sample, "C3", "C7"))
    removed = ce.remove_criterion(ce.remove_criterion(sample, "C3"), "C7")
    assert [c.id for c in off.criteria] == [c.id for c in removed.criteria]
    assert off.values == removed.values
    assert all(off.dm_inputs[d].pairwise == removed.dm_inputs[d].pairwise for d in off.dm_inputs)
    assert _scores(run_all(off)) == _scores(run_all(removed))


def test_the_full_case_keeps_the_switched_off_data(sample):
    s = _switch_off(sample, "C7")
    assert [c.id for c in s.criteria][-1] == "C7"
    assert all("C7" in row for row in s.values.values())
    assert all(len(i.criteria) == 7 and len(i.pairwise) == 7 for i in s.dm_inputs.values())
    view = ce.active_view(s)
    assert all("C7" not in row for row in view.values.values())
    assert all(i.criteria == ["C1", "C2", "C3", "C4", "C5", "C6"] and len(i.pairwise) == 6 for i in view.dm_inputs.values())


def test_switched_off_criteria_do_not_block_the_analysis(sample):
    s = sample.model_copy(deep=True)
    s.criteria[2].active = False  # C3 is a cost criterion
    for a in s.alternatives:
        s.values[a.id]["C3"] = 0.0  # a zero cost value would block the analysis if C3 were in use
    assert ce.blocking_problems(s) == []
    s.criteria[2].active = True
    assert any("cannot be 0" in p for p in ce.blocking_problems(s))


def test_fewer_than_the_minimum_in_use_is_blocked(sample):
    s = _switch_off(sample, "C4", "C5", "C6", "C7")
    assert ce.blocking_problems(s) == []
    s = _switch_off(s, "C3")
    assert any("criteria in use" in p for p in ce.blocking_problems(s))


def test_merge_pairwise_writes_back_only_the_shown_pairs(sample):
    full_ids = [c.id for c in sample.criteria]
    inp = sample.dm_inputs["DM1"]
    shown = ["C1", "C2", "C4"]
    part = [[1, 5, 3], ["1/5", 1, 2], ["1/3", "1/2", 1]]
    merged = ce.merge_pairwise(full_ids, inp.pairwise, inp.criteria, shown, part)
    assert merged[0][1] == 5 and merged[1][0] == "1/5" and merged[0][3] == 3 and merged[1][3] == 2 and merged[3][1] == "1/2"
    for i in range(7):
        for j in range(7):
            if full_ids[i] in shown and full_ids[j] in shown:
                continue
            assert merged[i][j] == inp.pairwise[i][j]  # everything about the other criteria is untouched


def test_fingerprint_follows_the_criteria_in_use(sample):
    base = session_fingerprint(sample)
    assert session_fingerprint(_switch_off(sample, "C7")) != base
    # an edit that only touches a switched-off criterion does not change what the analysis sees
    s = _switch_off(sample, "C7")
    fp = session_fingerprint(s)
    s2 = s.model_copy(deep=True)
    s2.values["A1"]["C7"] = 12345.0
    assert session_fingerprint(s2) == fp
