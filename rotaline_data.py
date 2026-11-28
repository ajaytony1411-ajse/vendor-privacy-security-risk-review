# -*- coding: utf-8 -*-
"""Single source of truth for the Rotaline Ltd vendor privacy and security review.

Fictional scenario. Harbourside Community Aid and Rotaline Ltd are invented.
Every risk, gap, question, safeguard and action lives here, and validate()
checks scores and cross references before the report is built.
"""

# ---------------------------------------------------------------- context --
CLIENT = {
    "name": "Harbourside Community Aid",
    "profile": "Small Hampshire charity running a food bank and homelessness support, "
               "with 12 staff, about 200 volunteers and an income of about £640,000.",
}

VENDOR = {
    "name": "Rotaline Ltd",
    "profile": "UK software provider offering a hosted system for volunteer rotas, shift "
               "sign up, SMS reminders and volunteer contact records. Around 40 staff.",
    "tier": "Standard tier, about £1,800 a year",
    "use": "Replace paper rotas and a shared spreadsheet. Coordinators would build rotas, "
           "volunteers would sign up for shifts on their phones, and reminders would go "
           "out by SMS.",
}

REVIEW = {
    "name": "Vendor Privacy and Security Risk Review",
    "ref": "VRR-2026-01",
    "date": "28 November 2026",
    "reviewer": "Ajay Tony",
    "scope": "Review, before signing, of Rotaline's handling of Harbourside personal data: "
             "what data it holds, where, who can access it, which subprocessors receive "
             "it, and what the draft contract commits Rotaline to.",
    "method": "Desk review of the documents Rotaline supplied, a completed security "
              "questionnaire and a 45 minute call with Rotaline's account manager. Each "
              "risk is scored for likelihood and impact on a 1 to 5 scale. The overall "
              "rating is set by the highest scoring risk.",
    "limits": "No technical testing was done and no claims were verified on site. "
              "Findings rely on what Rotaline provided by 25 November 2026. This is a "
              "fictional scenario built for a portfolio.",
}

DOCUMENTS = [
    ("Security questionnaire response", "Version 1, returned 6 November 2026"),
    ("Data processing agreement template", "Version 3.1"),
    ("Subprocessor list", "Published September 2026"),
    ("SOC 2 Type II report", "Period July 2024 to June 2025, no bridge letter"),
    ("Security overview", "Marketing document, undated"),
    ("Privacy notice", "Last updated March 2026"),
]

FRAMEWORKS = [
    "UK GDPR Article 28 (processors), Article 32 (security of processing) and "
    "Chapter V (international transfers)",
    "Data Protection Act 2018, and the Data (Use and Access) Act 2025 amendments to UK "
    "GDPR and PECR where in force",
    "Privacy and Electronic Communications Regulations 2003 (PECR) Regulation 6",
    "ISO/IEC 27001:2022 Annex A 5.19 to 5.23 (supplier relationships and cloud services)",
    "Cyber Essentials (access control and secure configuration)",
]

# ---------------------------------------------------------- data handling --
DATA_HANDLING = [
    {"area": "Data categories",
     "finding": "Names, phone numbers, email and postal addresses, emergency contacts and "
                "availability. A free text notes field is also available.",
     "status": "Adequate"},
    {"area": "Free text notes",
     "finding": "Coordinators plan to record health and access needs and DBS check status "
                "here. That is special category and criminal offence data, and the field "
                "cannot be restricted by role.",
     "status": "Gap"},
    {"area": "Storage location",
     "finding": "Primary hosting in the UK region of a major public cloud provider.",
     "status": "Adequate"},
    {"area": "Encryption",
     "finding": "TLS 1.2 or higher in transit and AES 256 at rest, with keys held in the "
                "cloud provider's key management service. Tested in the SOC 2 report to "
                "June 2025, and Rotaline confirms no change since.",
     "status": "Adequate"},
    {"area": "Retention",
     "finding": "Customers can set retention periods, but the default keeps records "
                "indefinitely.",
     "status": "Partial"},
    {"area": "Backups",
     "finding": "Daily backups kept for 35 days in the UK. Whether deletion reaches backups "
                "is not stated.",
     "status": "Partial"},
    {"area": "Deletion on exit",
     "finding": "Data is deleted \"on request\". No timescale and no deletion certificate.",
     "status": "Gap"},
]

ACCESS = [
    {"area": "Vendor support access",
     "finding": "Support staff can open any customer's account without that customer's "
                "approval. Rotaline says access is logged, but logs are only available on "
                "request.",
     "status": "Gap"},
    {"area": "Customer admin roles",
     "finding": "Three roles (administrator, coordinator, volunteer) with sensible "
                "separation of what each can see.",
     "status": "Adequate"},
    {"area": "Multi factor authentication",
     "finding": "Available but off by default. Administrators cannot enforce it for all "
                "users on the Standard tier.",
     "status": "Partial"},
    {"area": "Single sign on",
     "finding": "Only on the Professional tier, which Harbourside is not buying.",
     "status": "Partial"},
    {"area": "Activity logging",
     "finding": "Customer logins are visible in the admin console. Support access logs are "
                "not.",
     "status": "Partial"},
    {"area": "Joiners and leavers",
     "finding": "Harbourside removes leavers by hand. No automatic lock for inactive "
                "accounts.",
     "status": "Partial"},
]

SUBPROCESSORS = [
    {"name": "Hosting provider (major public cloud)", "service": "Application hosting and backups",
     "data": "All customer data", "location": "United Kingdom",
     "transfer": "Not required", "assurance": "ISO 27001 and SOC 2 held by the provider"},
    {"name": "Product analytics provider", "service": "Usage analytics in the web app",
     "data": "User identifiers, IP addresses, pages viewed", "location": "United States",
     "transfer": "Not stated", "assurance": "None provided"},
    {"name": "SMS gateway provider", "service": "Shift reminder text messages",
     "data": "Phone numbers and message content", "location": "Ireland",
     "transfer": "UK adequacy regulations (EEA)", "assurance": "ISO 27001 stated, not seen"},
    {"name": "Support desk platform", "service": "Customer support tickets",
     "data": "Contact details of customer staff, anything pasted into tickets",
     "location": "United States",
     "transfer": "UK Extension to the EU–US Data Privacy Framework (stated)",
     "assurance": "SOC 2 stated, not seen"},
    {"name": "Email delivery provider", "service": "Account and password reset emails",
     "data": "Email addresses and names", "location": "Ireland",
     "transfer": "UK adequacy regulations (EEA)", "assurance": "ISO 27001 stated, not seen"},
]

# ------------------------------------------------------------------ risks --
RISKS = [
    {"id": "R01", "title": "Unapproved vendor support access",
     "description": "Rotaline support staff can view any volunteer record without "
                    "Harbourside's approval, and Harbourside cannot see when they do.",
     "likelihood": 4, "impact": 4, "refs": ["G03"],
     "mapping": "UK GDPR Art. 28(3)(a) and (b), Art. 32; ISO 27001 A 5.20"},
    {"id": "R02", "title": "Undocumented transfer to a US analytics provider",
     "description": "User identifiers go to a US analytics provider with no stated "
                    "transfer mechanism. Rotaline may also use the analytics for its own "
                    "purposes, and the in-app tracking may need consent.",
     "likelihood": 4, "impact": 3, "refs": ["G02"],
     "mapping": "UK GDPR Chapter V, Art. 28(2) and (4); PECR Reg. 6"},
    {"id": "R03", "title": "Sensitive data in an unrestricted notes field",
     "description": "Health needs and DBS status would sit in a free text field every "
                    "coordinator can read, with no Article 9 or 10 condition or "
                    "appropriate policy document recorded.",
     "likelihood": 4, "impact": 4, "refs": [],
     "mapping": "UK GDPR Art. 5(1)(c), Art. 9, Art. 10; DPA 2018 Sch. 1 para 18"},
    {"id": "R04", "title": "Account takeover without enforced MFA",
     "description": "Coordinator accounts protected by password only could be taken over "
                    "through phishing or reused passwords, exposing all volunteer records.",
     "likelihood": 3, "impact": 4, "refs": ["G06"],
     "mapping": "UK GDPR Art. 32; Cyber Essentials access control"},
    {"id": "R05", "title": "Late breach notification",
     "description": "Article 33(2) only requires \"without undue delay\". With no hour "
                    "figure in the contract, Harbourside cannot plan around its own 72 hour "
                    "deadline to report to the ICO.",
     "likelihood": 3, "impact": 4, "refs": ["G04"],
     "mapping": "UK GDPR Art. 28(3)(f), Art. 33(1) and (2)"},
    {"id": "R06", "title": "Out of date security assurance",
     "description": "The SOC 2 report ended in June 2025, the next one is overdue, and there "
                    "is no ISO 27001 certificate, so controls since then are not "
                    "independently evidenced.",
     "likelihood": 3, "impact": 3, "refs": ["G01", "G06"],
     "mapping": "ISO 27001 A 5.19, A 5.22, A 5.23"},
    {"id": "R07", "title": "Data kept after the contract ends",
     "description": "With deletion only \"on request\" and backups unclear, volunteer data "
                    "may outlive the contract.",
     "likelihood": 3, "impact": 3, "refs": ["G05"],
     "mapping": "UK GDPR Art. 5(1)(e), Art. 28(3)(g)"},
    {"id": "R08", "title": "Sensitive detail in SMS messages",
     "description": "Reminder text passed to the SMS provider and shown on phone lock "
                    "screens could reveal more than the shift time and place.",
     "likelihood": 2, "impact": 3, "refs": [],
     "mapping": "UK GDPR Art. 5(1)(c), Art. 5(1)(f), Art. 25"},
    {"id": "R09", "title": "Volunteer data copied into support tickets",
     "description": "Records pasted into tickets would sit in a US support platform outside "
                    "Harbourside's retention settings.",
     "likelihood": 2, "impact": 3, "refs": ["G03"],
     "mapping": "UK GDPR Art. 28(4), Chapter V"},
]

# ----------------------------------------------------------- evidence gaps --
GAPS = [
    {"id": "G01", "requested": "SOC 2 Type II report for the most recent period",
     "received": "Report for July 2024 to June 2025 only; the July 2025 to June 2026 "
                 "report was not supplied",
     "why": "Controls after June 2025 are not independently evidenced.", "risks": ["R06"]},
    {"id": "G02", "requested": "Transfer mechanism for each subprocessor outside the UK and EEA",
     "received": "\"Not stated\" for the analytics provider",
     "why": "Without a mechanism the transfer may be unlawful, and Harbourside remains "
            "accountable as controller.",
     "risks": ["R02"]},
    {"id": "G03", "requested": "Support access policy and a sample of support access logs",
     "received": "Policy summary; logs \"available on request\" but not supplied",
     "why": "Harbourside cannot confirm access is limited, approved or reviewed.",
     "risks": ["R01", "R09"]},
    {"id": "G04", "requested": "Breach notification commitment in hours",
     "received": "\"Without undue delay\"",
     "why": "Harbourside cannot plan to meet the 72 hour ICO deadline.", "risks": ["R05"]},
    {"id": "G05", "requested": "Deletion procedure, including backups, and a sample certificate",
     "received": "\"On request\"",
     "why": "No assurance that data leaves Rotaline's systems after exit.", "risks": ["R07"]},
    {"id": "G06", "requested": "Latest penetration test summary",
     "received": "\"Available under NDA\", not yet provided",
     "why": "No independent view of how the application resists attack.",
     "risks": ["R04", "R06"]},
]

# ---------------------------------------------------------------- questions --
QUESTIONS = [
    {"id": "Q01", "text": "Please send your SOC 2 Type II report for July 2025 to June 2026, "
                          "or explain why it is not available and when it will be.",
     "links": ["G01", "R06"]},
    {"id": "Q02", "text": "Do you plan to certify to ISO/IEC 27001? If so, what scope and "
                          "by when?", "links": ["R06"]},
    {"id": "Q03", "text": "What data does the analytics provider receive, which transfer "
                          "mechanism covers it, do you use it for your own purposes, and can "
                          "analytics be switched off for our account?", "links": ["G02", "R02"]},
    {"id": "Q04", "text": "How much notice do you give before adding or changing a "
                          "subprocessor, and can we object?", "links": ["R02", "R08", "R09"]},
    {"id": "Q05", "text": "How is support access to a customer account approved, and can we "
                          "require our approval each time?", "links": ["G03", "R01"]},
    {"id": "Q06", "text": "Please send a sample support access log. Can customers see these "
                          "logs in the admin console?", "links": ["G03", "R01"]},
    {"id": "Q07", "text": "Can administrators enforce MFA for every user on the Standard "
                          "tier?", "links": ["R04"]},
    {"id": "Q08", "text": "Within how many hours of becoming aware of a breach will you "
                          "notify us, and what will the notice contain?", "links": ["G04", "R05"]},
    {"id": "Q09", "text": "How long after termination is our data deleted, does that include "
                          "backups, and will you confirm deletion in writing?",
     "links": ["G05", "R07"]},
    {"id": "Q10", "text": "Can the notes field be restricted by role or switched off?",
     "links": ["R03"]},
    {"id": "Q11", "text": "What does the SMS provider keep, and for how long is message "
                          "content retained?", "links": ["R08"]},
    {"id": "Q12", "text": "Do support staff ever copy customer records into tickets, and how "
                          "long are tickets kept?", "links": ["R09"]},
    {"id": "Q13", "text": "Please share the latest penetration test summary, its date, and "
                          "the status of any high or critical findings.", "links": ["G06", "R04"]},
    {"id": "Q14", "text": "Do you hold Cyber Essentials or Cyber Essentials Plus? Please send "
                          "the current certificate.", "links": ["R04", "R06"]},
]

# ------------------------------------------------------ contract safeguards --
SAFEGUARDS = [
    {"id": "C01", "clause": "Processing on instructions",
     "requirement": "Process Harbourside data only on documented instructions; staff with "
                    "access bound by confidentiality.", "risks": ["R01", "R03"],
     "basis": "Article 28 minimum"},
    {"id": "C02", "clause": "Subprocessors",
     "requirement": "Current list annexed; 30 days' written notice of changes with a right "
                    "to object; equivalent terms flowed down.", "risks": ["R02", "R08", "R09"],
     "basis": "Article 28 minimum"},
    {"id": "C03", "clause": "International transfers",
     "requirement": "No transfer outside the UK or EEA without an IDTA, the UK Addendum or "
                    "an adequacy route, plus a transfer risk assessment on request.",
     "risks": ["R02", "R09"], "basis": "Goes further"},
    {"id": "C04", "clause": "Breach notification",
     "requirement": "Notify Harbourside within 24 hours of becoming aware, with the "
                    "information listed in Article 33(3).", "risks": ["R05"],
     "basis": "Goes further"},
    {"id": "C05", "clause": "Security measures schedule",
     "requirement": "Encryption as described, MFA that customers can enforce, annual "
                    "independent penetration test.", "risks": ["R04"],
     "basis": "Goes further"},
    {"id": "C06", "clause": "Audit and assurance",
     "requirement": "Annual SOC 2 Type II report, with a bridge letter accepted only for a "
                    "gap of up to 6 months; right to audit on reasonable notice.",
     "risks": ["R06"], "basis": "Article 28 minimum"},
    {"id": "C07", "clause": "Return and deletion",
     "requirement": "Export in CSV within 30 days of exit; deletion, including backups, "
                    "within 90 days; written confirmation.", "risks": ["R07"],
     "basis": "Article 28 minimum"},
    {"id": "C08", "clause": "Support access",
     "requirement": "Support access only with Harbourside approval each time, logged, with "
                    "logs supplied within 5 working days of request.", "risks": ["R01", "R09"],
     "basis": "Goes further"},
]


def id_range(rows):
    return "{} to {}".format(rows[0]["id"], rows[-1]["id"])

# --------------------------------------------------------- follow up actions --
ACTIONS = [
    {"id": "A01", "action": "Send questions {} to Rotaline and chase answers. Each gap "
                            "closes once answered.".format(id_range(QUESTIONS)),
     "owner": "Operations Manager", "due": "15 Jan 2027",
     "clears": ["G01", "G02", "G03", "G04", "G05", "G06"]},
    {"id": "A02", "action": "Negotiate safeguards {} into the contract and DPA "
                            "before signing.".format(id_range(SAFEGUARDS)),
     "owner": "Chief Executive", "due": "12 Feb 2027", "clears": ["R01", "R02", "R05", "R07"]},
    {"id": "A03", "action": "Require analytics to be switched off for Harbourside's account, "
                            "or complete a transfer risk assessment.",
     "owner": "Data Protection Lead", "due": "29 Jan 2027", "clears": ["R02"]},
    {"id": "A04", "action": "Confirm MFA can be enforced and switch it on for every "
                            "coordinator and administrator at go live.",
     "owner": "Operations Manager", "due": "26 Feb 2027", "clears": ["R04"]},
    {"id": "A05", "action": "Stop recording health details in notes. Record DBS status only "
                            "as \"check complete\", still treated as criminal offence data, "
                            "and write the appropriate policy document.",
     "owner": "Volunteer Coordinator", "due": "26 Feb 2027", "clears": ["R03"]},
    {"id": "A06", "action": "Complete a DPIA for the rota system before go live.",
     "owner": "Data Protection Lead", "due": "12 Feb 2027", "clears": ["R02", "R03"]},
    {"id": "A07", "action": "Add Rotaline's breach contact and the 24 hour clause to the "
                            "incident response plan.",
     "owner": "Operations Manager", "due": "26 Feb 2027", "clears": ["R05"]},
    {"id": "A08", "action": "Add Rotaline to the supplier register with an annual review "
                            "and a yearly SOC 2 Type II report request.",
     "owner": "Data Protection Lead", "due": "31 Mar 2027", "clears": ["R06"]},
    {"id": "A09", "action": "Write SMS templates that name only the shift time and site, "
                            "with no reference to the service.",
     "owner": "Volunteer Coordinator", "due": "26 Feb 2027", "clears": ["R08"]},
    {"id": "A10", "action": "Report the review outcome and conditions to the Finance and "
                            "Risk Committee and record its decision before signing.",
     "owner": "Chief Executive", "due": "5 Feb 2027", "clears": []},
]

# ----------------------------------------------------------------- scoring --
RATING_BANDS = [
    (17, 25, "Critical", "C00000", "FFFFFF"),
    (10, 16, "High", "ED7D31", "000000"),
    (5, 9, "Moderate", "FFC000", "000000"),
    (1, 4, "Low", "70AD47", "FFFFFF"),
]

RECOMMENDATIONS = {
    "Critical": "Do not proceed until conditions are met",
    "High": "Approve with conditions",
    "Moderate": "Approve with minor conditions",
    "Low": "Approve",
}

STATUS_SHADE = {"Adequate": "E2EFDA", "Partial": "FFF2CC", "Gap": "F8CBAD"}


def score(r):
    return r["likelihood"] * r["impact"]


def rating_for(s):
    for lo, hi, label, _fill, _font in RATING_BANDS:
        if lo <= s <= hi:
            return label
    raise ValueError(f"score {s} is outside 1 to 25")


def colours_for(label):
    for _lo, _hi, name, fill, font in RATING_BANDS:
        if name == label:
            return fill, font
    raise ValueError(f"unknown rating {label}")


def top_risks(n=3):
    return sorted(RISKS, key=lambda r: (-score(r), r["id"]))[:n]


def overall_rating():
    return rating_for(max(score(r) for r in RISKS))


def recommendation():
    return RECOMMENDATIONS[overall_rating()]


def validate():
    tables = {"R": RISKS, "G": GAPS, "Q": QUESTIONS, "C": SAFEGUARDS, "A": ACTIONS}
    known = set()
    for prefix, rows in tables.items():
        for row in rows:
            rid = row["id"]
            if not (rid.startswith(prefix) and rid[1:].isdigit()):
                raise ValueError(f"badly formed ID {rid}")
            if rid in known:
                raise ValueError(f"duplicate ID {rid}")
            known.add(rid)
    for r in RISKS:
        for key in ("likelihood", "impact"):
            if not 1 <= r[key] <= 5:
                raise ValueError(f"{r['id']} {key} {r[key]} is outside 1 to 5")
    for rows, key, allowed in ((RISKS, "refs", "G"), (GAPS, "risks", "R"),
                               (QUESTIONS, "links", "GR"), (SAFEGUARDS, "risks", "R"),
                               (ACTIONS, "clears", "GR")):
        for row in rows:
            for ref in row[key]:
                if ref not in known:
                    raise ValueError(f"{row['id']} points at unknown ID {ref}")
                if ref[0] not in allowed:
                    raise ValueError(f"{row['id']} {key} cannot point at {ref}")
    for row in DATA_HANDLING + ACCESS:
        if "status" not in row:
            raise ValueError(f"{row.get('area', '?')} has no status")
    treated = {i for c in SAFEGUARDS for i in c["risks"]} | {i for a in ACTIONS for i in a["clears"]}
    for r in RISKS:
        if r["id"] not in treated:
            raise ValueError(f"{r['id']} has no safeguard or action")
    for s in DATA_HANDLING + ACCESS:
        if s["status"] not in STATUS_SHADE:
            raise ValueError(f"unknown status {s['status']}")
    for c in SAFEGUARDS:
        if c["basis"] not in ("Article 28 minimum", "Goes further"):
            raise ValueError(f"{c['id']} has unknown basis {c['basis']}")
