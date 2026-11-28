# Vendor Privacy and Security Risk Review: Rotaline Ltd

A short third party risk review, done before signing: the kind of assessment a small
organisation should run before it hands personal data to a software vendor.

> **Fictional scenario.** Harbourside Community Aid and Rotaline Ltd are invented. Any
> resemblance to a real company is unintended.

**Report:** [PDF](Rotaline_Vendor_Risk_Review.pdf) (7 pages, viewable on GitHub) ·
[Word](Rotaline_Vendor_Risk_Review.docx)

## The scenario

Harbourside Community Aid, a small Hampshire food bank and homelessness charity, wants to
replace paper rotas with Rotaline, a hosted volunteer rota system. About 200 volunteers'
names, phone numbers, addresses and emergency contacts would move into it, and
coordinators planned to record health needs and DBS status in a free text notes field.

The same charity appears in my earlier project, a
[GRC risk register and linked internal audit report](https://github.com/ajaytony1411-ajse/charity-grc-risk-register-audit).
This review is the next step in that story: checking a new supplier before signing.

## Outcome

**Overall risk rating: High. Recommendation: approve with conditions.**

| | Count |
|---|---|
| Risks scored | 9 (5 High, 4 Moderate) |
| Evidence gaps | 6 |
| Questions for the vendor | 14 |
| Contract safeguards | 8 |
| Follow up actions with owners | 10 |

The vendor is not all bad. Encryption is its best evidenced control and hosting is in the
UK, and the report says so. The problems are in who can reach the data (support staff can open any
customer account without approval), where some of it goes (a US analytics provider with no
stated transfer mechanism), and what the contract promises (no breach notice deadline, no
deletion timescale).

## How the pieces connect

Every item carries an ID, and each one points to the next. One example chain:

| Step | Item |
|---|---|
| Risk | **R01** Unapproved vendor support access (likelihood 4 × impact 4 = 16, High) |
| Evidence gap | **G03** Support access logs "available on request" but never supplied |
| Question | **Q05** How is support access approved, and can we require our approval each time? |
| Contract safeguard | **C08** Support access only with Harbourside approval, logged, logs within 5 working days |
| Action | **A02** Chief Executive negotiates C01 to C08 into the contract by 12 Feb 2027 |

## What it covers

1. Executive summary with overall rating and top three risks
2. Scope, method and limits
3. Vendor and service profile
4. Data handling: categories, location, encryption, retention, backups, deletion
5. Access: vendor support, admin roles, MFA, SSO, logging, joiners and leavers
6. Subprocessors: data shared, location, transfer mechanism, assurance
7. Key risks, scored on a 5 × 5 scale and mapped to the law and standards
8. Evidence gaps
9. Questions for the vendor
10. Contract safeguards
11. Follow up actions with owners and dates
12. Appendix: rating scale and documents reviewed

Mapped to UK GDPR Articles 9, 10, 28, 32 and 33 and Chapter V, the Data Protection Act
2018 (with Data (Use and Access) Act 2025 amendments where in force), PECR,
ISO/IEC 27001:2022 Annex A 5.19 to 5.23, and Cyber Essentials.

## How it is built

All content lives in one Python dataset, [`rotaline_data.py`](rotaline_data.py). Before the
report is written, `validate()` checks that every ID is unique, every reference points at
something that exists, every risk has at least one safeguard or action, and every score is
in range. The overall rating is calculated from the highest risk score, never typed in, so
it cannot drift from the detail.

```
pip install python-docx pytest
python build_report.py     # writes Rotaline_Vendor_Risk_Review.docx
python -m pytest           # checks the data, the report and this README's counts
```

Designed and published 2026.
