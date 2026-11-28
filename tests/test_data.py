import copy

import pytest

import rotaline_data as D


def test_counts_in_spec_range():
    assert 8 <= len(D.RISKS) <= 10
    assert 5 <= len(D.GAPS) <= 7
    assert 10 <= len(D.QUESTIONS) <= 14
    assert 6 <= len(D.SAFEGUARDS) <= 10
    assert 8 <= len(D.ACTIONS) <= 10


def test_rating_bands():
    assert [D.rating_for(s) for s in (4, 5, 9, 10, 16, 17, 25)] == \
        ["Low", "Moderate", "Moderate", "High", "High", "Critical", "Critical"]


def test_overall_rating_follows_highest_risk(monkeypatch):
    risks = copy.deepcopy(D.RISKS)
    for r in risks:
        r["likelihood"], r["impact"] = 2, 2
    risks[0]["likelihood"], risks[0]["impact"] = 4, 5
    monkeypatch.setattr(D, "RISKS", risks)
    assert D.overall_rating() == "Critical"
    risks[0]["likelihood"], risks[0]["impact"] = 2, 3
    assert D.overall_rating() == "Moderate"


def test_validate_passes_on_shipped_data():
    D.validate()


def test_validate_rejects_dangling_reference(monkeypatch):
    qs = copy.deepcopy(D.QUESTIONS)
    qs[0]["links"] = ["R99"]
    monkeypatch.setattr(D, "QUESTIONS", qs)
    with pytest.raises(ValueError, match="R99"):
        D.validate()


def test_validate_rejects_untreated_risk(monkeypatch):
    target = D.RISKS[0]["id"]
    cs = copy.deepcopy(D.SAFEGUARDS)
    for c in cs:
        c["risks"] = [r for r in c["risks"] if r != target] or [D.RISKS[1]["id"]]
    acts = copy.deepcopy(D.ACTIONS)
    for a in acts:
        a["clears"] = [i for i in a["clears"] if i != target] or [D.RISKS[1]["id"]]
    monkeypatch.setattr(D, "SAFEGUARDS", cs)
    monkeypatch.setattr(D, "ACTIONS", acts)
    with pytest.raises(ValueError, match=target):
        D.validate()


def test_every_risk_is_treated():
    treated = {r for c in D.SAFEGUARDS for r in c["risks"]} | \
              {i for a in D.ACTIONS for i in a["clears"]}
    assert {r["id"] for r in D.RISKS} <= treated


def test_planted_facts_present():
    locations = " ".join(s["location"] for s in D.SUBPROCESSORS)
    assert "United States" in locations
    assert any(s["transfer"] == "Not stated" for s in D.SUBPROCESSORS)
    assert any(x["status"] == "Adequate" and "ncrypt" in x["area"] for x in D.DATA_HANDLING)


def test_ids_unique_and_well_formed():
    for prefix, rows in (("R", D.RISKS), ("G", D.GAPS), ("Q", D.QUESTIONS),
                         ("C", D.SAFEGUARDS), ("A", D.ACTIONS)):
        ids = [r["id"] for r in rows]
        assert len(ids) == len(set(ids))
        assert all(i.startswith(prefix) and i[1:].isdigit() for i in ids)
