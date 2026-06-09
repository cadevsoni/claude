"""
Validation logic for Tax Audit Forms
"""
import re
from datetime import datetime


PAN_PATTERN = re.compile(r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$')
TAN_PATTERN = re.compile(r'^[A-Z]{4}[0-9]{5}[A-Z]{1}$')
GSTIN_PATTERN = re.compile(r'^\d{2}[A-Z]{5}\d{4}[A-Z]{1}[1-9A-Z]{1}Z[0-9A-Z]{1}$')
PINCODE_PATTERN = re.compile(r'^\d{6}$')
MOBILE_PATTERN = re.compile(r'^[6-9]\d{9}$')
EMAIL_PATTERN = re.compile(r'^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$')
IFSC_PATTERN = re.compile(r'^[A-Z]{4}0[A-Z0-9]{6}$')


def validate_pan(pan: str) -> tuple[bool, str]:
    if not pan:
        return False, "PAN is required"
    pan = pan.upper().strip()
    if not PAN_PATTERN.match(pan):
        return False, "Invalid PAN format. Expected: AAAAA9999A (5 letters, 4 digits, 1 letter)"
    return True, ""


def validate_tan(tan: str) -> tuple[bool, str]:
    if not tan:
        return False, "TAN is required"
    tan = tan.upper().strip()
    if not TAN_PATTERN.match(tan):
        return False, "Invalid TAN format. Expected: AAAA99999A"
    return True, ""


def validate_gstin(gstin: str, required: bool = False) -> tuple[bool, str]:
    if not gstin:
        if required:
            return False, "GSTIN is required"
        return True, ""
    gstin = gstin.upper().strip()
    if not GSTIN_PATTERN.match(gstin):
        return False, "Invalid GSTIN format"
    return True, ""


def validate_date(date_str: str, required: bool = True) -> tuple[bool, str]:
    if not date_str or not date_str.strip():
        if required:
            return False, "Date is required"
        return True, ""
    date_str = date_str.strip()
    try:
        datetime.strptime(date_str, "%d/%m/%Y")
        return True, ""
    except ValueError:
        return False, "Invalid date format. Use DD/MM/YYYY"


def validate_assessment_year(ay: str) -> tuple[bool, str]:
    if not ay:
        return False, "Assessment Year is required"
    pattern = re.compile(r'^\d{4}-\d{2}$')
    if not pattern.match(ay):
        return False, "Assessment Year format: YYYY-YY (e.g., 2024-25)"
    parts = ay.split('-')
    year1 = int(parts[0])
    year2 = int(parts[1])
    if year2 != (year1 + 1) % 100:
        return False, "Assessment Year must be consecutive years (e.g., 2024-25)"
    if year1 < 2000 or year1 > 2099:
        return False, "Assessment Year out of valid range"
    return True, ""


def validate_financial_year(fy: str) -> tuple[bool, str]:
    if not fy:
        return False, "Financial Year is required"
    return validate_assessment_year(fy)


def validate_amount(value: str, field_name: str = "Amount", required: bool = False,
                    min_val: float = None, max_val: float = None) -> tuple[bool, str]:
    if not value or not str(value).strip():
        if required:
            return False, f"{field_name} is required"
        return True, ""
    try:
        num = float(str(value).replace(',', ''))
        if min_val is not None and num < min_val:
            return False, f"{field_name} must be >= {min_val}"
        if max_val is not None and num > max_val:
            return False, f"{field_name} must be <= {max_val}"
        return True, ""
    except ValueError:
        return False, f"{field_name} must be a valid number"


def validate_percentage(value: str, field_name: str = "Percentage",
                        required: bool = False) -> tuple[bool, str]:
    ok, msg = validate_amount(value, field_name, required, 0.0, 100.0)
    return ok, msg


def validate_pincode(pin: str, required: bool = False) -> tuple[bool, str]:
    if not pin:
        if required:
            return False, "PIN code is required"
        return True, ""
    if not PINCODE_PATTERN.match(pin.strip()):
        return False, "Invalid PIN code (must be 6 digits)"
    return True, ""


def validate_mobile(mobile: str, required: bool = False) -> tuple[bool, str]:
    if not mobile:
        if required:
            return False, "Mobile number is required"
        return True, ""
    if not MOBILE_PATTERN.match(mobile.strip()):
        return False, "Invalid mobile number (must start with 6-9, 10 digits)"
    return True, ""


def validate_email(email: str, required: bool = False) -> tuple[bool, str]:
    if not email:
        if required:
            return False, "Email is required"
        return True, ""
    if not EMAIL_PATTERN.match(email.strip()):
        return False, "Invalid email address"
    return True, ""


def validate_ifsc(ifsc: str, required: bool = False) -> tuple[bool, str]:
    if not ifsc:
        if required:
            return False, "IFSC code is required"
        return True, ""
    ifsc = ifsc.upper().strip()
    if not IFSC_PATTERN.match(ifsc):
        return False, "Invalid IFSC code format (e.g., SBIN0001234)"
    return True, ""


def validate_required(value: str, field_name: str) -> tuple[bool, str]:
    if not value or not str(value).strip():
        return False, f"{field_name} is required"
    return True, ""


def validate_max_length(value: str, max_len: int, field_name: str) -> tuple[bool, str]:
    if value and len(str(value)) > max_len:
        return False, f"{field_name} must not exceed {max_len} characters"
    return True, ""


def validate_integer(value: str, field_name: str = "Value", required: bool = False,
                     min_val: int = None, max_val: int = None) -> tuple[bool, str]:
    if not value or not str(value).strip():
        if required:
            return False, f"{field_name} is required"
        return True, ""
    try:
        num = int(str(value).strip())
        if min_val is not None and num < min_val:
            return False, f"{field_name} must be >= {min_val}"
        if max_val is not None and num > max_val:
            return False, f"{field_name} must be <= {max_val}"
        return True, ""
    except ValueError:
        return False, f"{field_name} must be a whole number"


def format_date_for_portal(date_str: str) -> str:
    """Convert DD/MM/YYYY to portal format DD/MM/YYYY (same, but ensures clean format)"""
    if not date_str:
        return ""
    try:
        dt = datetime.strptime(date_str.strip(), "%d/%m/%Y")
        return dt.strftime("%d/%m/%Y")
    except ValueError:
        return date_str


def validate_section_code(code: str, required: bool = False) -> tuple[bool, str]:
    """Validate Income Tax section codes"""
    if not code:
        if required:
            return False, "Section code is required"
        return True, ""
    pattern = re.compile(r'^[0-9]{1,3}[A-Za-z]{0,3}$')
    if not pattern.match(code.strip()):
        return False, "Invalid section code format"
    return True, ""
