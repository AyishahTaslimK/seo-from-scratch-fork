import pytest

from seolab import load_csv, load_json


def experiment(load):
    load("effect.py")
    return load("experiment.py")


def data():
    return load_json("week11/plan.json"), load_csv("week11/test_weeks.csv")


def test_periods_ignore_extra_weeks(load):
    plan, rows = data()
    assert experiment(load).periods({**plan, "after_weeks": 2}, rows) == (
        ["2026-03-23", "2026-03-30", "2026-04-06", "2026-04-13"], ["2026-04-20", "2026-04-27"]), \
        "a longer test does not change the plan"


def test_the_report_refuses_to_break_the_plan(load):
    m, (plan, rows) = experiment(load), data()
    assert m.problems(plan, rows) == []
    early = [r for r in rows if r["week"] < "2026-05-11"]
    assert m.problems(plan, early) == ["the test has not finished"], "three weeks are not four"
    with pytest.raises(ValueError, match="no result: the plan was not written before the test started; the test has not finished"):
        m.report({**plan, "written_on": plan["starts"]}, early)
    assert m.problems({**plan, "before_weeks": 13}, rows) == ["not enough weeks before the test"]


def test_every_pair_needs_one_page_in_each_group(load):
    m, (plan, rows) = experiment(load), data()
    wrong = ["a pair does not have one test page and one control page"]
    assert m.problems(plan, [r for r in rows if (r["pair"], r["group"]) != ("3", "control")]) == wrong
    assert m.problems(plan, rows + [{**rows[0], "page": "/extra"}]) == wrong


@pytest.mark.parametrize("low, high, want", [(1, 9, "ship"), (0, 9, "run again"), (-1, 12, "run again"), (-6, 5, "run again"),
                                             (-6, 4, "stop"), (-9, -2, "stop"), (1, 3, "ship")])
def test_the_rule_decides(load, low, high, want):
    assert experiment(load).decide({"worthwhile": 5}, low, high) == want


def test_finding_the_right_decision_is_to_run_it_again(load):
    m = experiment(load)
    text = m.report(*data())
    for line in ("- Pairs: 35", "test pages only: +12.7%. This is not the effect, because it includes the season.",
                 "- Effect compared with the control pages: +4.9%", "- Smallest effect worth shipping: +5%",
                 "- Decision: **run again**", "This result is only about these pages, this change and these weeks."):
        assert line in text, f"the report needs: {line}"
    assert "- Effects that the data does not rule out: -" in text
