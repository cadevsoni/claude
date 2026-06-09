"""
JSON Schema Builder for Form 3CB
For persons not required to get their accounts audited under any other law.
"""
from validation.validators import (validate_pan, validate_date, validate_assessment_year,
                                    validate_required, format_date_for_portal)


FORM_3CB_FIELDS = {
    "assessee": {
        "label": "Part I: Assessee Details",
        "fields": [
            {"key": "name", "label": "Name of Assessee", "type": "text", "required": True, "max_length": 100},
            {"key": "pan", "label": "PAN of Assessee", "type": "pan", "required": True},
            {"key": "fatherName", "label": "Father's Name (for Individual)", "type": "text",
             "required": False, "max_length": 100},
            {"key": "address", "label": "Registered Address", "type": "textarea", "required": True, "max_length": 500},
            {"key": "assessmentYear", "label": "Assessment Year (e.g. 2024-25)", "type": "ay", "required": True},
            {"key": "previousYear", "label": "Previous Year Ending (DD/MM/YYYY)", "type": "date", "required": True},
            {"key": "periodFrom", "label": "Period From (DD/MM/YYYY)", "type": "date", "required": True},
            {"key": "periodTo", "label": "Period To (DD/MM/YYYY)", "type": "date", "required": True},
            {"key": "typeOfBusiness", "label": "Nature / Type of Business / Profession", "type": "combo",
             "options": [
                 "Manufacturing", "Trading", "Service", "Profession - Medical",
                 "Profession - Legal", "Profession - CA/CMA/CS", "Profession - Engineering",
                 "Profession - Architecture", "Profession - Film/TV",
                 "Profession - Authorized Representative", "Profession - Interior Decoration",
                 "Commission Agent", "Contractor", "Financial Services",
                 "Real Estate", "IT/Software", "Hospitality", "Transport",
                 "Education", "Agriculture (Commercial)", "Other"
             ],
             "required": True},
        ]
    },
    "books": {
        "label": "Part II: Books of Accounts",
        "fields": [
            {"key": "booksExamined", "label": "Books of accounts examined", "type": "combo",
             "options": ["Cash Book", "Ledger", "Journal", "Cash Book and Ledger",
                         "Complete Books of Accounts", "Electronic Records"],
             "required": True},
            {"key": "booksAddress", "label": "Address where books of accounts are kept", "type": "textarea",
             "required": True, "max_length": 500},
            {"key": "branchDetails", "label": "Branch details (if applicable)", "type": "textarea",
             "required": False, "max_length": 500},
            {"key": "profitLossAccountDate", "label": "Profit & Loss Account Period To (DD/MM/YYYY)",
             "type": "date", "required": True},
            {"key": "balanceSheetDate", "label": "Balance Sheet Date (DD/MM/YYYY)", "type": "date", "required": True},
        ]
    },
    "observations": {
        "label": "Part III: Observations & Qualifications",
        "fields": [
            {"key": "isTrueAndCorrect", "label": "P&L and Balance Sheet true and correct?", "type": "yesno",
             "required": True},
            {"key": "isProperBooks", "label": "Proper books of accounts maintained?", "type": "yesno",
             "required": True},
            {"key": "isProperReturns", "label": "Proper returns from branches received?", "type": "yesno",
             "required": True},
            {"key": "qualifications", "label": "Qualifications/Remarks (if any)", "type": "textarea",
             "required": False, "max_length": 2000},
        ]
    },
    "auditor": {
        "label": "Part IV: Auditor Details",
        "fields": [
            {"key": "auditorName", "label": "Name of Auditor / Firm", "type": "text", "required": True,
             "max_length": 100},
            {"key": "auditorAddress", "label": "Address of Auditor", "type": "textarea", "required": True,
             "max_length": 500},
            {"key": "membershipNo", "label": "Membership No.", "type": "text", "required": True, "max_length": 10},
            {"key": "firmRegNo", "label": "Firm Registration No.", "type": "text", "required": False, "max_length": 10},
            {"key": "signDate", "label": "Date of Signing (DD/MM/YYYY)", "type": "date", "required": True},
            {"key": "place", "label": "Place", "type": "text", "required": True, "max_length": 100},
        ]
    }
}


def validate_3cb(data: dict) -> list[str]:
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
    ok, msg = validate_required(assessee.get("typeOfBusiness", ""), "Type of Business")
    if not ok:
        errors.append(msg)

    books = data.get("books", {})
    ok, msg = validate_required(books.get("booksExamined", ""), "Books of Accounts Examined")
    if not ok:
        errors.append(msg)
    ok, msg = validate_required(books.get("booksAddress", ""), "Books Address")
    if not ok:
        errors.append(msg)
    ok, msg = validate_date(books.get("profitLossAccountDate", ""))
    if not ok:
        errors.append(f"P&L Account Date: {msg}")
    ok, msg = validate_date(books.get("balanceSheetDate", ""))
    if not ok:
        errors.append(f"Balance Sheet Date: {msg}")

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

    return errors


def build_3cb_json(data: dict) -> dict:
    assessee = data.get("assessee", {})
    books = data.get("books", {})
    observations = data.get("observations", {})
    auditor = data.get("auditor", {})

    return {
        "formType": "3CB",
        "version": "1.0",
        "assesseeDetails": {
            "nameOfAssessee": assessee.get("name", "").strip(),
            "panOfAssessee": assessee.get("pan", "").upper().strip(),
            "fatherName": assessee.get("fatherName", "").strip(),
            "address": assessee.get("address", "").strip(),
            "assessmentYear": assessee.get("assessmentYear", "").strip(),
            "previousYear": format_date_for_portal(assessee.get("previousYear", "")),
            "periodFrom": format_date_for_portal(assessee.get("periodFrom", "")),
            "periodTo": format_date_for_portal(assessee.get("periodTo", "")),
            "natureOfBusiness": assessee.get("typeOfBusiness", "").strip(),
        },
        "booksOfAccounts": {
            "booksExamined": books.get("booksExamined", "").strip(),
            "addressWhereBooksKept": books.get("booksAddress", "").strip(),
            "branchDetails": books.get("branchDetails", "").strip(),
            "profitLossAccountDate": format_date_for_portal(books.get("profitLossAccountDate", "")),
            "balanceSheetDate": format_date_for_portal(books.get("balanceSheetDate", "")),
        },
        "observationsAndQualifications": {
            "isTrueAndCorrect": observations.get("isTrueAndCorrect", ""),
            "properBooksMainatained": observations.get("isProperBooks", ""),
            "properReturnFromBranches": observations.get("isProperReturns", ""),
            "qualificationsRemarks": observations.get("qualifications", "").strip(),
        },
        "auditorDetails": {
            "nameOfAuditor": auditor.get("auditorName", "").strip(),
            "addressOfAuditor": auditor.get("auditorAddress", "").strip(),
            "membershipNumber": auditor.get("membershipNo", "").strip(),
            "firmRegistrationNumber": auditor.get("firmRegNo", "").strip(),
            "dateOfSigning": format_date_for_portal(auditor.get("signDate", "")),
            "placeOfSigning": auditor.get("place", "").strip(),
        }
    }
