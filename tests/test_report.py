import docx
import pytest

import build_report as B
import rotaline_data as D


@pytest.fixture(scope="module")
def doc(tmp_path_factory):
    return docx.Document(B.build(str(tmp_path_factory.mktemp("o") / "r.docx")))


def _text(doc):
    parts = [p.text for p in doc.paragraphs]
    parts += [c.text for t in doc.tables for row in t.rows for c in row.cells]
    return "\n".join(parts)


def test_report_sections_in_order(doc):
    heads = [p.text for p in doc.paragraphs if p.style.name.startswith("Heading 1")]
    assert heads == B.SECTIONS


def test_every_id_appears(doc):
    text = _text(doc)
    for rows in (D.RISKS, D.GAPS, D.QUESTIONS, D.SAFEGUARDS, D.ACTIONS):
        for r in rows:
            assert r["id"] in text


def test_summary_shows_rating_and_recommendation(doc):
    text = _text(doc)
    assert D.overall_rating() in text and D.recommendation() in text


def test_fictional_label(doc):
    assert "fictional" in _text(doc).lower()


def test_safeguard_intro_names_article_28_minimum(doc):
    text = _text(doc)
    assert "in addition to the Article 28(3) minimum" not in text
    minimum = [c["id"] for c in D.SAFEGUARDS if c["basis"] == "Article 28 minimum"]
    assert minimum and all(i in text for i in minimum)


def test_readme_counts_match_data():
    import os
    readme = open(os.path.join(os.path.dirname(B.OUT), "README.md"), encoding="utf-8").read()
    ratings = [D.rating_for(D.score(r)) for r in D.RISKS]
    assert "| Risks scored | {} ({} High, {} Moderate) |".format(
        len(D.RISKS), ratings.count("High"), ratings.count("Moderate")) in readme
    for label, rows in (("Evidence gaps", D.GAPS), ("Questions for the vendor", D.QUESTIONS),
                        ("Contract safeguards", D.SAFEGUARDS),
                        ("Follow up actions with owners", D.ACTIONS)):
        assert "| {} | {} |".format(label, len(rows)) in readme
    assert "Overall risk rating: {}".format(D.overall_rating()) in readme


def test_no_hyphenated_headings():
    assert not any("-" in s for s in B.SECTIONS)


def test_report_word_count_within_limit(doc):
    assert len(_text(doc).split()) <= 3800
