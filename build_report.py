# -*- coding: utf-8 -*-
"""Build the Rotaline Ltd vendor privacy and security risk review (.docx).

Styling helpers are carried over from the Harbourside internal audit report
so the two portfolio pieces read as a set.
"""

import os

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

import rotaline_data as D

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "Rotaline_Vendor_Risk_Review.docx")

NAVY = RGBColor(0x1F, 0x38, 0x64)
SLATE = RGBColor(0x44, 0x54, 0x6A)
GREY = RGBColor(0x59, 0x59, 0x59)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
HDR_SHADE = "1F3864"
BAND_SHADE = "F2F5FA"

SECTIONS = [
    "Executive summary",
    "Scope and method",
    "Vendor and service profile",
    "Data handling",
    "Access",
    "Subprocessors",
    "Key risks",
    "Evidence gaps",
    "Questions for the vendor",
    "Contract safeguards",
    "Follow up actions",
    "Appendix: rating scale and documents reviewed",
]


# ------------------------------------------------------------------ helpers --
def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def cell_text(cell, text, bold=False, size=9, color=None, align=None, space_after=2):
    cell.text = ""
    p = cell.paragraphs[0]
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_after)
    first = True
    for line in str(text).split("\n"):
        if not first:
            p = cell.add_paragraph()
            p.paragraph_format.space_after = Pt(space_after)
            if align is not None:
                p.alignment = align
        first = False
        run = p.add_run(line)
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.name = "Calibri"
        if color is not None:
            run.font.color.rgb = color
    return cell


def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def keep_row_together(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def table_borders(table, colour="BFBFBF", size=4):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:{}".format(edge))
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(size))
        el.set(qn("w:color"), colour)
        borders.append(el)
    tblPr.append(borders)


def make_table(doc, headers, widths_cm, header_shade=HDR_SHADE):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    table_borders(t)
    hdr = t.rows[0]
    set_repeat_header(hdr)
    for i, h in enumerate(headers):
        shade(hdr.cells[i], header_shade)
        cell_text(hdr.cells[i], h, bold=True, size=9, color=WHITE,
                  align=WD_ALIGN_PARAGRAPH.CENTER)
        for p in hdr.cells[i].paragraphs:
            p.paragraph_format.keep_with_next = True  # header stays with first row
    prev = t._tbl.getprevious()
    if prev is not None and prev.tag == qn("w:p"):
        ppr = prev.get_or_add_pPr()
        kwn = OxmlElement("w:keepNext")
        ppr.insert(0, kwn)  # intro line stays with its table
    for row in t.rows:
        for i, w in enumerate(widths_cm):
            row.cells[i].width = Cm(w)
    return t


def add_row(table, values, widths_cm, band=False, sizes=9, aligns=None, bolds=None):
    row = table.add_row()
    keep_row_together(row)
    for i, v in enumerate(values):
        c = row.cells[i]
        c.width = Cm(widths_cm[i])
        if band:
            shade(c, BAND_SHADE)
        cell_text(c, v, size=sizes,
                  align=(aligns[i] if aligns else None),
                  bold=(bolds[i] if bolds else False))
    return row


def page_number_run(paragraph):
    for instr in ("PAGE", "NUMPAGES"):
        r = paragraph.add_run()
        f = OxmlElement("w:fldChar")
        f.set(qn("w:fldCharType"), "begin")
        r._r.append(f)
        r = paragraph.add_run()
        it = OxmlElement("w:instrText")
        it.set(qn("xml:space"), "preserve")
        it.text = " {} ".format(instr)
        r._r.append(it)
        r = paragraph.add_run()
        f = OxmlElement("w:fldChar")
        f.set(qn("w:fldCharType"), "end")
        r._r.append(f)
        if instr == "PAGE":
            paragraph.add_run(" of ")
    for run in paragraph.runs:
        run.font.size = Pt(8)
        run.font.color.rgb = GREY


def para(doc, text, size=10.5, bold=False, italic=False, color=None,
         align=None, space_after=8, space_before=0):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    if color is not None:
        r.font.color.rgb = color
    return p


def bullets(doc, items, size=10.5):
    for it in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(it)
        r.font.size = Pt(size)


def heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for r in h.runs:
        r.font.color.rgb = NAVY if level == 1 else SLATE
        r.font.name = "Calibri"
    h.paragraph_format.space_before = Pt(14 if level == 1 else 10)
    h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True
    return h


def rating_cell(cell, label):
    fill, font = D.colours_for(label)
    shade(cell, fill)
    cell_text(cell, label, bold=True, size=9, color=RGBColor.from_string(font),
              align=WD_ALIGN_PARAGRAPH.CENTER)


def status_cell(cell, status):
    shade(cell, D.STATUS_SHADE[status])
    cell_text(cell, status, bold=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER)


def ids(seq):
    return ", ".join(seq) if seq else "—"


def decorate(section):
    section.different_first_page_header_footer = True
    hp = section.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = hp.add_run("{}  |  {}  |  {}".format(D.CLIENT["name"], D.REVIEW["name"], D.REVIEW["ref"]))
    r.font.size = Pt(8)
    r.font.color.rgb = GREY
    for footer in (section.footer, section.first_page_footer):
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = fp.add_run("Fictional scenario for portfolio use    Page ")
        r.font.size = Pt(8)
        r.font.color.rgb = GREY
        page_number_run(fp)


# ---------------------------------------------------------------- sections --
W = 17.0  # usable width in cm


def cover(doc):
    para(doc, D.REVIEW["name"].upper(), size=11, bold=True, color=SLATE, space_before=60)
    para(doc, D.VENDOR["name"], size=28, bold=True, color=NAVY, space_after=2)
    para(doc, "Prepared for {}".format(D.CLIENT["name"]), size=13, color=SLATE, space_after=24)
    t = make_table(doc, ["Item", "Detail"], [5.0, 12.0])
    rows = [
        ("Reference", D.REVIEW["ref"]),
        ("Review date", D.REVIEW["date"]),
        ("Reviewer", D.REVIEW["reviewer"]),
        ("Overall risk rating", D.overall_rating()),
        ("Recommendation", D.recommendation()),
        ("Status", "Fictional scenario. Harbourside Community Aid and Rotaline Ltd are invented."),
    ]
    for i, (k, v) in enumerate(rows):
        row = add_row(t, (k, v), [5.0, 12.0], band=i % 2 == 1, bolds=(True, False))
        if k == "Overall risk rating":
            rating_cell(row.cells[1], v)
    doc.add_page_break()


def executive_summary(doc):
    heading(doc, SECTIONS[0])
    overall = D.overall_rating()
    para(doc, "{} plans to use {} to manage rotas and contact records for about 200 "
              "volunteers. The overall risk rating is {}, so the recommendation is: {}. "
              "The service is sound in places: encryption is its best evidenced control and "
              "data is hosted in the UK. The weaknesses are in who can reach the data, where some "
              "of it goes, and what the contract promises."
         .format(D.CLIENT["name"], D.VENDOR["name"], overall, D.recommendation().lower()))
    para(doc, "Top three risks", bold=True, color=SLATE, space_after=4)
    t = make_table(doc, ["ID", "Risk", "Score", "Rating"], [1.4, 11.2, 1.6, 2.8])
    for r in D.top_risks(3):
        s = D.score(r)
        row = add_row(t, (r["id"], r["title"], str(s), ""), [1.4, 11.2, 1.6, 2.8],
                      aligns=(None, None, WD_ALIGN_PARAGRAPH.CENTER, None))
        rating_cell(row.cells[3], D.rating_for(s))
    para(doc, "", space_after=4)
    para(doc, "Conditions before signing: safeguards {} agreed in the contract, "
              "answers to the vendor questions, and actions A03 to A06 complete before go "
              "live. Counts: {} risks, {} evidence gaps, {} questions, {} safeguards, {} "
              "actions.".format(D.id_range(D.SAFEGUARDS), len(D.RISKS), len(D.GAPS),
                                len(D.QUESTIONS), len(D.SAFEGUARDS), len(D.ACTIONS)))


def scope_and_method(doc):
    heading(doc, SECTIONS[1])
    para(doc, D.REVIEW["scope"])
    para(doc, D.REVIEW["method"])
    para(doc, "Limits: " + D.REVIEW["limits"], italic=True, color=GREY)
    para(doc, "Frameworks referenced:", bold=True, color=SLATE, space_after=4)
    bullets(doc, D.FRAMEWORKS)


def vendor_profile(doc):
    heading(doc, SECTIONS[2])
    para(doc, D.VENDOR["profile"] + " " + D.VENDOR["tier"] + ".")
    para(doc, "Intended use: " + D.VENDOR["use"])
    para(doc, "Role: Rotaline would act as a processor for Harbourside, which remains the "
              "controller and stays accountable for the data.")


def findings_table(doc, rows):
    widths = [3.6, 11.0, 2.4]
    t = make_table(doc, ["Area", "Finding", "Status"], widths)
    for i, x in enumerate(rows):
        row = add_row(t, (x["area"], x["finding"], ""), widths, band=i % 2 == 1,
                      bolds=(True, False, False))
        status_cell(row.cells[2], x["status"])


def data_handling(doc):
    heading(doc, SECTIONS[3])
    para(doc, "What Rotaline would hold, where it sits and how long it stays.")
    findings_table(doc, D.DATA_HANDLING)


def access(doc):
    heading(doc, SECTIONS[4])
    para(doc, "Who can reach Harbourside data, on both sides, and what records that access.")
    findings_table(doc, D.ACCESS)


def subprocessors(doc):
    heading(doc, SECTIONS[5])
    para(doc, "Rotaline uses {} subprocessors. Each one receives Harbourside data, so each "
              "one needs a lawful basis for any transfer and evidence of its security."
         .format(len(D.SUBPROCESSORS)))
    widths = [3.4, 3.6, 2.4, 4.0, 3.6]
    t = make_table(doc, ["Subprocessor", "Data shared", "Location", "Transfer mechanism",
                         "Assurance"], widths)
    for i, s in enumerate(D.SUBPROCESSORS):
        row = add_row(t, (s["name"] + "\n" + s["service"], s["data"], s["location"],
                          s["transfer"], s["assurance"]), widths, band=i % 2 == 1,
                      sizes=8.5)
        if s["transfer"] == "Not stated":
            shade(row.cells[3], D.STATUS_SHADE["Gap"])


def key_risks(doc):
    heading(doc, SECTIONS[6])
    para(doc, "Each risk is scored as likelihood × impact on a 1 to 5 scale, before the "
              "safeguards and actions below are applied.")
    widths = [1.2, 9.6, 0.9, 0.9, 1.2, 2.0, 1.2]
    t = make_table(doc, ["ID", "Risk", "L", "I", "Score", "Rating", "Gaps"], widths)
    centre = WD_ALIGN_PARAGRAPH.CENTER
    for i, r in enumerate(D.RISKS):
        s = D.score(r)
        body = "{}\n{}\nMaps to: {}".format(r["title"], r["description"], r["mapping"])
        row = add_row(t, (r["id"], body, str(r["likelihood"]), str(r["impact"]), str(s), "",
                          ids(r["refs"])), widths, band=i % 2 == 1, sizes=8.5,
                      aligns=(None, None, centre, centre, centre, None, centre))
        rating_cell(row.cells[5], D.rating_for(s))
        row.cells[1].paragraphs[0].runs[0].font.bold = True


def evidence_gaps(doc):
    heading(doc, SECTIONS[7])
    widths = [1.2, 4.6, 4.2, 5.4, 1.6]
    t = make_table(doc, ["ID", "Requested", "Received", "Why it matters", "Risks"], widths)
    for i, g in enumerate(D.GAPS):
        add_row(t, (g["id"], g["requested"], g["received"], g["why"], ids(g["risks"])),
                widths, band=i % 2 == 1, sizes=8.5)


def questions(doc):
    heading(doc, SECTIONS[8])
    para(doc, "To be sent to Rotaline under action A01. Each question links to the gap or "
              "risk it answers.")
    widths = [1.2, 13.4, 2.4]
    t = make_table(doc, ["ID", "Question", "Links"], widths)
    for i, q in enumerate(D.QUESTIONS):
        add_row(t, (q["id"], q["text"], ids(q["links"])), widths, band=i % 2 == 1, sizes=8.5)


def safeguards(doc):
    heading(doc, SECTIONS[9])
    minimum = [c["id"] for c in D.SAFEGUARDS if c["basis"] == "Article 28 minimum"]
    further = [c["id"] for c in D.SAFEGUARDS if c["basis"] == "Goes further"]
    para(doc, "Clauses Harbourside should require in the contract and data processing "
              "agreement. {} cover the Article 28 minimum, written to Harbourside's needs; "
              "{} go further.".format(ids(minimum), ids(further)))
    widths = [1.2, 3.4, 10.0, 2.4]
    t = make_table(doc, ["ID", "Clause", "Requirement", "Covers"], widths)
    for i, c in enumerate(D.SAFEGUARDS):
        add_row(t, (c["id"], c["clause"], c["requirement"], ids(c["risks"])), widths,
                band=i % 2 == 1, sizes=8.5, bolds=(False, True, False, False))


def actions(doc):
    heading(doc, SECTIONS[10])
    widths = [1.2, 8.0, 3.2, 2.2, 2.4]
    t = make_table(doc, ["ID", "Action", "Owner", "Due", "Clears"], widths)
    for i, a in enumerate(D.ACTIONS):
        add_row(t, (a["id"], a["action"], a["owner"], a["due"], ids(a["clears"])), widths,
                band=i % 2 == 1, sizes=8.5)
    para(doc, "", space_after=4)
    para(doc, "The Operations Manager tracks these actions and reports progress to the "
              "Finance and Risk Committee. The review is reopened if Rotaline's answers "
              "change any score.", size=10)


def appendix(doc):
    heading(doc, SECTIONS[11])
    para(doc, "Rating scale (likelihood × impact)", bold=True, color=SLATE, space_after=4)
    widths = [3.0, 3.0, 11.0]
    t = make_table(doc, ["Score", "Rating", "Recommendation if this is the highest risk"],
                   widths)
    for lo, hi, label, _f, _ft in D.RATING_BANDS:
        row = add_row(t, ("{} to {}".format(lo, hi), "", D.RECOMMENDATIONS[label]), widths)
        rating_cell(row.cells[1], label)
    para(doc, "", space_after=4)
    para(doc, "Documents reviewed", bold=True, color=SLATE, space_after=4)
    widths = [7.0, 10.0]
    t = make_table(doc, ["Document", "Version or period"], widths)
    for i, (name, ver) in enumerate(D.DOCUMENTS):
        add_row(t, (name, ver), widths, band=i % 2 == 1)


# ================================================================= document ==
def build(out_path=OUT):
    D.validate()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.0)
    sec.top_margin = sec.bottom_margin = Cm(1.8)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    decorate(sec)

    cover(doc)
    for part in (executive_summary, scope_and_method, vendor_profile, data_handling,
                 access, subprocessors, key_risks, evidence_gaps, questions, safeguards,
                 actions, appendix):
        part(doc)

    doc.core_properties.title = "{}: {}".format(D.REVIEW["name"], D.VENDOR["name"])
    doc.core_properties.author = D.REVIEW["reviewer"]
    doc.save(out_path)
    return out_path


if __name__ == "__main__":
    print(build())
