"""
JSON Schema Builder for Form 3CA
For companies/entities whose accounts are required to be audited under any other law.
"""
from validation.validators import (validate_pan, validate_date, validate_assessment_year,
                                    validate_required, format_date_for_portal)


FORM_3CA_FIELDS = {
    "assessee": {
        "label": "Part I: Assessee Details",
        "fields": [
            {"key": "name", "label": "Name of Assessee", "type": "text", "required": True, "max_length": 100},
            {"key": "pan", "label": "PAN of Assessee", "type": "pan", "required": True},
            {"key": "address", "label": "Address", "type": "textarea", "required": True, "max_length": 500},
            {"key": "assessmentYear", "label": "Assessment Year (e.g. 2024-25)", "type": "ay", "required": True},
            {"key": "previousYear", "label": "Previous Year Ending (DD/MM/YYYY)", "type": "date", "required": True},
            {"key": "periodFrom", "label": "Period From (DD/MM/YYYY)", "type": "date", "required": True},
            {"key": "periodTo", "label": "Period To (DD/MM/YYYY)", "type": "date", "required": True},
        ]
    },
    "auditor": {
        "label": "Part II: Auditor Details",
        "fields": [
            {"key": "auditorName", "label": "Name of Auditor", "type": "text", "required": True, "max_length": 100},
            {"key": "auditorAddress", "label": "Address of Auditor", "type": "textarea", "required": True, "max_length": 500},
            {"key": "membershipNo", "label": "Membership No. of Auditor", "type": "text", "required": True, "max_length": 10},
            {"key": "firmRegNo", "label": "Firm Registration No.", "type": "text", "required": False, "max_length": 10},
            {"key": "signDate", "label": "Date of Signing (DD/MM/YYYY)", "type": "date", "required": True},
            {"key": "place", "label": "Place of Signing", "type": "text", "required": True, "max_length": 100},
        ]
    },
    "audit": {
        "label": "Part III: Audit Information",
        "fields": [
            {"key": "actUnderAudit", "label": "Act under which accounts audited", "type": "combo",
             "options": ["Companies Act, 2013", "Banking Regulation Act, 1949",
                         "Insurance Act, 1938", "Electricity Act, 2003",
                         "Other applicable law"],
             "required": True},
            {"key": "auditReportDate", "label": "Date of Audit Report (DD/MM/YYYY)", "type": "date", "required": True},
            {"key": "auditReportNo", "label": "Audit Report Reference/No.", "type": "text", "required": False, "max_length": 50},
            {"key": "isTrueAndFair", "label": "Accounts give true and fair view?", "type": "yesno", "required": True},
            {"key": "observationsRemarks", "label": "Observations/Qualifications (if any)", "type": "textarea",
             "required": False, "max_length": 2000},
            {"key": "annexureAttached", "label": "Annexure (Form 3CD) attached?", "type": "yesno", "required": True},
        ]
    }
}


def validate_3ca(data: dict) -> list[str]:
    errors = []

    assessee = data.get("assessee", {})
    ok, msg = validate_required(assessee.get("name", ""), "Name of Assessee")
    if not ok:
        errors.append(msg)
    ok, msg = validate_pan(assessee.get("pan", ""))
    if not ok:
        errors.append(f"Assessee PAN: {msg}")
    ok, msg = validate_assessment_year(assessee.get("assessmentYear", ""))
    if not ok:
        errors.append(f"Assessment Year: {msg}")
    ok, msg = validate_date(assessee.get("previousYear", ""))
    if not ok:
        errors.append(f"Previous Year: {msg}")
    ok, msg = validate_date(assessee.get("periodFrom", ""))
    if not ok:
        errors.append(f"Period From: {msg}")
    ok, msg = validate_date(assessee.get("periodTo", ""))
    if not ok:
        errors.append(f"Period To: {msg}")

    auditor = data.get("auditor", {})
    ok, msg = validate_required(auditor.get("auditorName", ""), "Auditor Name")
    if not ok:
        errors.append(msg)
    ok, msg = validate_required(auditor.get("membershipNo", ""), "Membership No.")
    if not ok:
        errors.append(msg)
    ok, msg = validate_date(auditor.get("signDate", ""))
    if not ok:
        errors.append(f"Sign Date: {msg}")

    audit = data.get("audit", {})
    ok, msg = validate_required(audit.get("actUnderAudit", ""), "Act Under Audit")
    if not ok:
        errors.append(msg)
    ok, msg = validate_date(audit.get("auditReportDate", ""))
    if not ok:
        errors.append(f"Audit Report Date: {msg}")

    return errors


def build_3ca_json(data: dict) -> dict:
    assessee = data.get("assessee", {})
    auditor = data.get("auditor", {})
    audit = data.get("audit", {})

    return {
        "formType": "3CA",
        "version": "1.0",
        "assesseeDetails": {
            "nameOfAssessee": assessee.get("name", "").strip(),
            "panOfAssessee": assessee.get("pan", "").upper().strip(),
            "addressOfAssessee": assessee.get("address", "").strip(),
            "assessmentYear": assessee.get("assessmentYear", "").strip(),
            "previousYear": format_date_for_portal(assessee.get("previousYear", "")),
            "periodFrom": format_date_for_portal(assessee.get("periodFrom", "")),
            "periodTo": format_date_for_portal(assessee.get("periodTo", "")),
        },
        "auditorDetails": {
            "nameOfAuditor": auditor.get("auditorName", "").strip(),
            "addressOfAuditor": auditor.get("auditorAddress", "").strip(),
            "membershipNumber": auditor.get("membershipNo", "").strip(),
            "firmRegistrationNumber": auditor.get("firmRegNo", "").strip(),
            "dateOfSigning": format_date_for_portal(auditor.get("signDate", "")),
            "placeOfSigning": auditor.get("place", "").strip(),
        },
        "auditInformation": {
            "actUnderWhichAudited": audit.get("actUnderAudit", "").strip(),
            "dateOfAuditReport": format_date_for_portal(audit.get("auditReportDate", "")),
            "auditReportReferenceNo": audit.get("auditReportNo", "").strip(),
            "accountsTrueAndFair": audit.get("isTrueAndFair", ""),
            "observationsRemarks": audit.get("observationsRemarks", "").strip(),
            "annexureForm3CDAttached": audit.get("annexureAttached", ""),
        }
    }
