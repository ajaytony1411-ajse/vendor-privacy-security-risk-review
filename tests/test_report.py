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


def test_report_word_count_within_limit(doc):
    assert len(_text(doc).split()) <= 3800
