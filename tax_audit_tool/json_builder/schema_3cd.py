"""
JSON Schema Builder for Form 3CD
Statement of Particulars - All Clauses 1 through 44
"""
from validation.validators import (validate_pan, validate_date, validate_assessment_year,
                                    validate_required, validate_amount, format_date_for_portal,
                                    validate_gstin)


# ─────────────────────────────────────────────────────────────────
# Clause definitions for UI generation
# Each clause: key, label, type, required, options (for combos), fields (for sub-groups)
# ─────────────────────────────────────────────────────────────────
CLAUSES = [
    # ── Part A: General ─────────────────────────────────────────
    {
        "clause": "1",
        "label": "Clause 1: Name of Assessee",
        "part": "Part A",
        "fields": [
            {"key": "nameOfAssessee", "label": "Name of Assessee", "type": "text", "required": True, "max_length": 100},
        ]
    },
    {
        "clause": "2",
        "label": "Clause 2: Address of Assessee",
        "part": "Part A",
        "fields": [
            {"key": "address", "label": "Address", "type": "textarea", "required": True, "max_length": 500},
        ]
    },
    {
        "clause": "3",
        "label": "Clause 3: PAN",
        "part": "Part A",
        "fields": [
            {"key": "pan", "label": "PAN of Assessee", "type": "pan", "required": True},
        ]
    },
    {
        "clause": "4",
        "label": "Clause 4: Whether assessee is liable to pay indirect tax",
        "part": "Part A",
        "fields": [
            {"key": "liableForIndirectTax", "label": "Liable to pay indirect tax (GST/Excise/Customs/Service Tax etc.)?",
             "type": "yesno", "required": True},
            {"key": "gstin", "label": "GSTIN (if applicable)", "type": "gstin", "required": False},
            {"key": "gstRegistrationDate", "label": "GST Registration Date (DD/MM/YYYY)",
             "type": "date", "required": False},
            {"key": "indirectTaxDetails", "label": "Other Indirect Tax Registration Details",
             "type": "textarea", "required": False, "max_length": 500},
        ]
    },
    {
        "clause": "5",
        "label": "Clause 5: Nature of Business / Profession",
        "part": "Part A",
        "fields": [
            {"key": "natureOfBusiness", "label": "Nature of Business/Profession",
             "type": "combo", "required": True,
             "options": [
                 "01 - Manufacturing", "02 - Trading", "03 - Commission Agent",
                 "04 - Builder", "05 - Contractor", "06 - Professional - Medical",
                 "07 - Professional - Legal", "08 - Professional - CA/CMA/CS",
                 "09 - Professional - Engineering", "10 - Professional - Architecture",
                 "11 - Professional - Film/TV", "12 - Financial Services",
                 "13 - IT/Software Services", "14 - Real Estate",
                 "15 - Hospitality/Hotels/Restaurants", "16 - Transport",
                 "17 - Education", "18 - Banking/Insurance",
                 "19 - Retail", "20 - Other"
             ]},
            {"key": "businessCode", "label": "Business Code (as per ITR)", "type": "text",
             "required": False, "max_length": 10},
            {"key": "businessDescription", "label": "Description of Business", "type": "textarea",
             "required": False, "max_length": 500},
        ]
    },
    {
        "clause": "6",
        "label": "Clause 6: Books of Accounts",
        "part": "Part A",
        "fields": [
            {"key": "booksType", "label": "Type of Books Maintained", "type": "combo", "required": True,
             "options": ["Manual", "Computerized", "Both Manual and Computerized"]},
            {"key": "booksAddress", "label": "Address where books are maintained",
             "type": "textarea", "required": True, "max_length": 500},
            {"key": "booksExamined", "label": "List of Books Examined", "type": "textarea",
             "required": True, "max_length": 1000},
        ]
    },
    {
        "clause": "7",
        "label": "Clause 7: Method of Accounting",
        "part": "Part A",
        "fields": [
            {"key": "methodOfAccounting", "label": "Method of Accounting",
             "type": "combo", "required": True,
             "options": ["Mercantile (Accrual)", "Cash", "Hybrid"]},
            {"key": "changeInMethod", "label": "Change in method during the year?", "type": "yesno", "required": True},
            {"key": "effectOfChange", "label": "Effect of change in P&L (if applicable)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "8",
        "label": "Clause 8: Method of Valuation of Closing Stock",
        "part": "Part A",
        "fields": [
            {"key": "stockValuationMethod", "label": "Method of Valuation of Stock",
             "type": "combo", "required": True,
             "options": ["FIFO", "Weighted Average", "Specific Identification", "Market Price", "Other"]},
            {"key": "changeInValuation", "label": "Change in method of valuation?", "type": "yesno", "required": True},
            {"key": "deviationFromAS2", "label": "Deviation from AS-2?", "type": "yesno", "required": True},
            {"key": "deviationDetails", "label": "Deviation details (if any)", "type": "textarea",
             "required": False, "max_length": 1000},
        ]
    },
    # ── Part B: Particulars regarding turnover ──────────────────
    {
        "clause": "9",
        "label": "Clause 9: Section 145A (Valuation of Inventory)",
        "part": "Part B",
        "fields": [
            {"key": "sec145AApplicable", "label": "Section 145A applicable?", "type": "yesno", "required": True},
            {"key": "deviationFromSec145A", "label": "Deviation from Sec. 145A?", "type": "yesno", "required": False},
            {"key": "amountOfDeviation", "label": "Amount of Deviation (₹)", "type": "amount", "required": False},
        ]
    },
    {
        "clause": "10",
        "label": "Clause 10: Disallowances / Additions under Section 145A",
        "part": "Part B",
        "fields": [
            {"key": "sec145ADisallowance", "label": "Amount of Disallowance/Addition (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "11",
        "label": "Clause 11: Amounts Debited to P&L – Capital Expenditure",
        "part": "Part B",
        "fields": [
            {"key": "capitalExpDebited", "label": "Capital Expenditure debited to P&L (₹)", "type": "amount",
             "required": False},
            {"key": "personalExpDebited", "label": "Personal Expenditure debited to P&L (₹)", "type": "amount",
             "required": False},
            {"key": "advertisingDebited", "label": "Advertisement exp. in newspaper of political party (₹)",
             "type": "amount", "required": False},
            {"key": "expenditureAtClub", "label": "Expenditure at club – entrance fee/subscription (₹)",
             "type": "amount", "required": False},
            {"key": "expenditureAtClubFacility", "label": "Expenditure at club – as facility to employees (₹)",
             "type": "amount", "required": False},
            {"key": "penaltyFines", "label": "Penalty / Fines for violation of law (₹)", "type": "amount",
             "required": False},
            {"key": "otherAmountsDebited", "label": "Other amounts debited to P&L – details",
             "type": "textarea", "required": False, "max_length": 1000},
        ]
    },
    {
        "clause": "12",
        "label": "Clause 12: Profits assessable on presumptive basis",
        "part": "Part B",
        "fields": [
            {"key": "presumptiveTaxApplicable", "label": "Any portion of income on presumptive basis (Sec 44AD/44ADA/44AE)?",
             "type": "yesno", "required": True},
            {"key": "sec44AD", "label": "Income u/s 44AD (₹)", "type": "amount", "required": False},
            {"key": "sec44ADA", "label": "Income u/s 44ADA (₹)", "type": "amount", "required": False},
            {"key": "sec44AE", "label": "Income u/s 44AE (₹)", "type": "amount", "required": False},
        ]
    },
    {
        "clause": "13",
        "label": "Clause 13: Method of Accounting for Specified Persons",
        "part": "Part B",
        "fields": [
            {"key": "specifiedPersonApplicable", "label": "Assessee is specified person u/s 145B?",
             "type": "yesno", "required": True},
            {"key": "sec145BDetails", "label": "Details u/s 145B", "type": "textarea",
             "required": False, "max_length": 500},
        ]
    },
    # ── Part B continued ─────────────────────────────────────────
    {
        "clause": "14",
        "label": "Clause 14: Depreciation (Method & Rate)",
        "part": "Part B",
        "fields": [
            {"key": "depreciationMethod", "label": "Method of Depreciation", "type": "combo", "required": True,
             "options": ["Written Down Value (WDV)", "Straight Line Method (SLM)", "Both WDV and SLM"]},
            {"key": "depreciationAsPerBooks", "label": "Depreciation as per books (₹)", "type": "amount",
             "required": True},
            {"key": "depreciationAsPerIT", "label": "Depreciation as per Income Tax (₹)", "type": "amount",
             "required": True},
            {"key": "excessDepreciation", "label": "Excess depreciation (books over IT) (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "15",
        "label": "Clause 15: Amounts Admissible u/s 33AB, 33ABA, 35",
        "part": "Part B",
        "fields": [
            {"key": "sec33AB", "label": "Amount u/s 33AB - Tea/Coffee/Rubber Development Account (₹)",
             "type": "amount", "required": False},
            {"key": "sec33ABA", "label": "Amount u/s 33ABA - Site Restoration Fund (₹)", "type": "amount",
             "required": False},
            {"key": "sec35i", "label": "Amount u/s 35(1)(i) - Scientific Research (₹)", "type": "amount",
             "required": False},
            {"key": "sec35ii", "label": "Amount u/s 35(1)(ii) - Approved Research Association (₹)",
             "type": "amount", "required": False},
            {"key": "sec35iia", "label": "Amount u/s 35(1)(iia) - Company for Scientific Research (₹)",
             "type": "amount", "required": False},
            {"key": "sec35iii", "label": "Amount u/s 35(1)(iii) - Statistical Research Association (₹)",
             "type": "amount", "required": False},
            {"key": "sec35iv", "label": "Amount u/s 35(1)(iv) - Capital Expenditure (₹)", "type": "amount",
             "required": False},
            {"key": "sec352AA", "label": "Amount u/s 35(2AA) - National Laboratory (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "16",
        "label": "Clause 16: Bonus/PF/Gratuity",
        "part": "Part B",
        "fields": [
            {"key": "bonusActualPaid", "label": "Bonus paid as per Payment of Bonus Act (₹)",
             "type": "amount", "required": False},
            {"key": "bonusActualPaymentDate", "label": "Date of actual payment of Bonus (DD/MM/YYYY)",
             "type": "date", "required": False},
            {"key": "pfEmployerContribution", "label": "Employer's contribution to PF (₹)", "type": "amount",
             "required": False},
            {"key": "pfPaymentDate", "label": "Date of payment to PF (DD/MM/YYYY)", "type": "date",
             "required": False},
            {"key": "gratuityFundContribution", "label": "Contribution to Gratuity Fund (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "17",
        "label": "Clause 17: Contributions to Recognised PF/Other Funds",
        "part": "Part B",
        "fields": [
            {"key": "recognisedPFContribution", "label": "Employer contribution – Recognised PF (₹)",
             "type": "amount", "required": False},
            {"key": "recognisedPFPaymentDate", "label": "Date of Payment (DD/MM/YYYY)", "type": "date",
             "required": False},
            {"key": "esicContribution", "label": "ESIC Contribution (₹)", "type": "amount", "required": False},
            {"key": "esicPaymentDate", "label": "ESIC Payment Date (DD/MM/YYYY)", "type": "date",
             "required": False},
        ]
    },
    {
        "clause": "18",
        "label": "Clause 18: Amounts Debited to P&L – Personal Expenses",
        "part": "Part B",
        "fields": [
            {"key": "amountChargeable", "label": "Amounts chargeable u/s 28 (₹)", "type": "amount",
             "required": False},
            {"key": "companiesActProvision", "label": "Provision for payment of income-tax (₹)",
             "type": "amount", "required": False},
        ]
    },
    {
        "clause": "19",
        "label": "Clause 19: Amounts Admissible under Section 36",
        "part": "Part B",
        "fields": [
            {"key": "sec36_1_i", "label": "Sec 36(1)(i) - Insurance premium (₹)", "type": "amount",
             "required": False},
            {"key": "sec36_1_ia", "label": "Sec 36(1)(ia) - Medical insurance premium (₹)", "type": "amount",
             "required": False},
            {"key": "sec36_1_ii", "label": "Sec 36(1)(ii) - Bonus to employees (₹)", "type": "amount",
             "required": False},
            {"key": "sec36_1_iii", "label": "Sec 36(1)(iii) - Interest on borrowed capital (₹)", "type": "amount",
             "required": False},
            {"key": "sec36_1_iv", "label": "Sec 36(1)(iv) - Employer contribution PF (₹)", "type": "amount",
             "required": False},
            {"key": "sec36_1_v", "label": "Sec 36(1)(v) - Employer contribution Gratuity (₹)", "type": "amount",
             "required": False},
            {"key": "sec36_1_vi", "label": "Sec 36(1)(vi) - Deduction for animals (₹)", "type": "amount",
             "required": False},
            {"key": "sec36_1_vii", "label": "Sec 36(1)(vii) - Bad debts written off (₹)", "type": "amount",
             "required": False},
            {"key": "sec36_1_viia", "label": "Sec 36(1)(viia) - Provision for bad and doubtful debts (₹)",
             "type": "amount", "required": False},
            {"key": "sec36_1_ix", "label": "Sec 36(1)(ix) - Expenditure on family planning (₹)",
             "type": "amount", "required": False},
        ]
    },
    {
        "clause": "20",
        "label": "Clause 20: Admissible Amounts u/s 37",
        "part": "Part B",
        "fields": [
            {"key": "generalExpenses", "label": "General Business Expenses u/s 37 (₹)", "type": "amount",
             "required": False},
            {"key": "capitalExpDisallowed", "label": "Capital/Personal exp. disallowed (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "21",
        "label": "Clause 21: Amounts Debited to P&L – Sections 40, 40A, 43B",
        "part": "Part B",
        "fields": [
            {"key": "sec40a_ia", "label": "Sec 40(a)(ia) – TDS default disallowance (₹)", "type": "amount",
             "required": False},
            {"key": "sec40a_ic", "label": "Sec 40(a)(ic) – Fringe Benefit Tax (₹)", "type": "amount",
             "required": False},
            {"key": "sec40a_ii", "label": "Sec 40(a)(ii) – Income Tax/Wealth Tax paid (₹)", "type": "amount",
             "required": False},
            {"key": "sec40a_iii", "label": "Sec 40(a)(iii) – Salary paid outside India w/o TDS (₹)",
             "type": "amount", "required": False},
            {"key": "sec40A2", "label": "Sec 40A(2) – Payments to related parties in excess (₹)",
             "type": "amount", "required": False},
            {"key": "sec40A3", "label": "Sec 40A(3) – Cash payment > ₹10,000 (₹)", "type": "amount",
             "required": False},
            {"key": "sec40A3a", "label": "Sec 40A(3A) – Unpaid liabilities converted to cash (₹)",
             "type": "amount", "required": False},
            {"key": "sec43B_a", "label": "Sec 43B(a) – Tax/duty unpaid (₹)", "type": "amount", "required": False},
            {"key": "sec43B_b", "label": "Sec 43B(b) – Employer PF/ESI unpaid (₹)", "type": "amount",
             "required": False},
            {"key": "sec43B_c", "label": "Sec 43B(c) – Bonus/commission unpaid (₹)", "type": "amount",
             "required": False},
            {"key": "sec43B_d", "label": "Sec 43B(d) – Interest on bank loan unpaid (₹)", "type": "amount",
             "required": False},
            {"key": "sec43B_e", "label": "Sec 43B(e) – Leave encashment unpaid (₹)", "type": "amount",
             "required": False},
            {"key": "sec43B_f", "label": "Sec 43B(f) – Sum payable to Indian Railways (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "22",
        "label": "Clause 22: Amounts under Section 43CA",
        "part": "Part B",
        "fields": [
            {"key": "sec43CA_applicable", "label": "Section 43CA applicable (immovable property)?",
             "type": "yesno", "required": True},
            {"key": "sec43CA_amount", "label": "Amount assessed u/s 43CA (₹)", "type": "amount", "required": False},
        ]
    },
    {
        "clause": "23",
        "label": "Clause 23: Amounts Received in Previous Year",
        "part": "Part B",
        "fields": [
            {"key": "sumChargeable", "label": "Sums chargeable to tax u/s 41 (₹)", "type": "amount",
             "required": False},
            {"key": "sec41_details", "label": "Details of amounts received (Section/Amount)",
             "type": "textarea", "required": False, "max_length": 1000},
        ]
    },
    {
        "clause": "24",
        "label": "Clause 24: Particulars of Loans and Deposits",
        "part": "Part B",
        "fields": [
            {"key": "loanTakenCash", "label": "Loans taken in cash > ₹20,000 (Sec 269SS) (₹)",
             "type": "amount", "required": False},
            {"key": "loanRepaidCash", "label": "Loans repaid in cash > ₹20,000 (Sec 269T) (₹)",
             "type": "amount", "required": False},
            {"key": "sec269SS_details", "label": "Details of Sec 269SS violations", "type": "textarea",
             "required": False, "max_length": 1000},
            {"key": "sec269T_details", "label": "Details of Sec 269T violations", "type": "textarea",
             "required": False, "max_length": 1000},
        ]
    },
    {
        "clause": "24a",
        "label": "Clause 24A: TDS/TCS Defaults",
        "part": "Part B",
        "fields": [
            {"key": "tdsDefault", "label": "TDS deducted but not deposited (₹)", "type": "amount",
             "required": False},
            {"key": "tcsDefault", "label": "TCS collected but not deposited (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "25",
        "label": "Clause 25: Details of Prior Period Items",
        "part": "Part B",
        "fields": [
            {"key": "priorPeriodItems", "label": "Prior period items included in P&L?", "type": "yesno",
             "required": True},
            {"key": "priorPeriodAmount", "label": "Amount of Prior Period Items (₹)", "type": "amount",
             "required": False},
            {"key": "priorPeriodDetails", "label": "Details of Prior Period Items", "type": "textarea",
             "required": False, "max_length": 1000},
        ]
    },
    {
        "clause": "26",
        "label": "Clause 26: Section 269SS – Acceptance of Loans",
        "part": "Part B",
        "fields": [
            {"key": "sec269SS_violation", "label": "Any contravention of Sec 269SS?", "type": "yesno",
             "required": True},
            {"key": "sec269SS_amount", "label": "Amount of contravention u/s 269SS (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "27",
        "label": "Clause 27: Section 269T – Repayment of Loans",
        "part": "Part B",
        "fields": [
            {"key": "sec269T_violation", "label": "Any contravention of Sec 269T?", "type": "yesno",
             "required": True},
            {"key": "sec269T_amount", "label": "Amount of contravention u/s 269T (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "28",
        "label": "Clause 28: Details of Brought Forward Losses",
        "part": "Part B",
        "fields": [
            {"key": "bfLoss", "label": "Brought forward losses (₹)", "type": "amount", "required": False},
            {"key": "bfLossDetails", "label": "Details (Year, Head, Amount)", "type": "textarea",
             "required": False, "max_length": 1000},
        ]
    },
    {
        "clause": "29",
        "label": "Clause 29: Deduction under Section 32AC",
        "part": "Part B",
        "fields": [
            {"key": "sec32AC_applicable", "label": "Section 32AC applicable?", "type": "yesno", "required": True},
            {"key": "sec32AC_amount", "label": "Deduction u/s 32AC (₹)", "type": "amount", "required": False},
        ]
    },
    {
        "clause": "30",
        "label": "Clause 30: Payments to Related Parties – Section 40A(2)",
        "part": "Part B",
        "fields": [
            {"key": "relatedPartyPayments", "label": "Payments to specified persons u/s 40A(2) (₹)",
             "type": "amount", "required": False},
            {"key": "relatedPartyDetails", "label": "Details of related party transactions",
             "type": "textarea", "required": False, "max_length": 2000},
        ]
    },
    {
        "clause": "30a",
        "label": "Clause 30A: Transfer Pricing Adjustments",
        "part": "Part B",
        "fields": [
            {"key": "tpApplicable", "label": "Transfer Pricing applicable (Sec 92CE)?",
             "type": "yesno", "required": True},
            {"key": "tpAdjustmentAmount", "label": "Primary TP Adjustment Amount (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "30b",
        "label": "Clause 30B: Secondary Adjustment – Section 92CE",
        "part": "Part B",
        "fields": [
            {"key": "sec92CE_applicable", "label": "Sec 92CE secondary adjustment applicable?",
             "type": "yesno", "required": True},
            {"key": "sec92CE_amount", "label": "Secondary adjustment amount (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "30c",
        "label": "Clause 30C: GAAR – General Anti-Avoidance Rules",
        "part": "Part B",
        "fields": [
            {"key": "gaarApplicable", "label": "Impermissible avoidance arrangement (GAAR)?",
             "type": "yesno", "required": True},
            {"key": "gaarDetails", "label": "GAAR arrangement details (if applicable)",
             "type": "textarea", "required": False, "max_length": 1000},
        ]
    },
    {
        "clause": "31",
        "label": "Clause 31: Acceptance/Repayment of Loans via Proper Channel",
        "part": "Part B",
        "fields": [
            {"key": "loanAcceptedBanking", "label": "Loan accepted through banking channel (₹)",
             "type": "amount", "required": False},
            {"key": "loanRepaidBanking", "label": "Loan repaid through banking channel (₹)",
             "type": "amount", "required": False},
        ]
    },
    {
        "clause": "32",
        "label": "Clause 32: Audit under other Laws",
        "part": "Part B",
        "fields": [
            {"key": "auditUnderOtherLaw", "label": "Audit under any other law during the year?",
             "type": "yesno", "required": True},
            {"key": "otherAuditAct", "label": "Act/Law under which audited", "type": "text",
             "required": False, "max_length": 200},
            {"key": "otherAuditDate", "label": "Date of such Audit Report (DD/MM/YYYY)", "type": "date",
             "required": False},
        ]
    },
    {
        "clause": "33",
        "label": "Clause 33: Exempt Income and Deductions",
        "part": "Part B",
        "fields": [
            {"key": "exemptIncome", "label": "Details of exempt income credited to P&L",
             "type": "textarea", "required": False, "max_length": 1000},
            {"key": "exemptIncomeAmount", "label": "Total exempt income (₹)", "type": "amount", "required": False},
        ]
    },
    {
        "clause": "34",
        "label": "Clause 34: TDS/TCS Compliance",
        "part": "Part B",
        "fields": [
            {"key": "tdsDeductedAmount", "label": "Total TDS deducted (₹)", "type": "amount", "required": False},
            {"key": "tdsDepositedAmount", "label": "Total TDS deposited (₹)", "type": "amount", "required": False},
            {"key": "tcsCollectedAmount", "label": "Total TCS collected (₹)", "type": "amount", "required": False},
            {"key": "tcsDepositedAmount", "label": "Total TCS deposited (₹)", "type": "amount", "required": False},
            {"key": "tdsDefault_34", "label": "TDS default cases (section-wise)?", "type": "textarea",
             "required": False, "max_length": 1000},
            {"key": "form15G15H", "label": "Form 15G/15H received?", "type": "yesno", "required": False},
            {"key": "form15GAmount", "label": "Aggregate amount on which 15G/15H received (₹)",
             "type": "amount", "required": False},
        ]
    },
    {
        "clause": "34a",
        "label": "Clause 34A: TDS Section-wise Defaults",
        "part": "Part B",
        "fields": [
            {"key": "sec194Default", "label": "Sec 194 – Dividend TDS default (₹)", "type": "amount",
             "required": False},
            {"key": "sec194ADefault", "label": "Sec 194A – Interest TDS default (₹)", "type": "amount",
             "required": False},
            {"key": "sec194CDefault", "label": "Sec 194C – Contractor TDS default (₹)", "type": "amount",
             "required": False},
            {"key": "sec194HDefault", "label": "Sec 194H – Commission/Brokerage TDS default (₹)",
             "type": "amount", "required": False},
            {"key": "sec194IDefault", "label": "Sec 194I – Rent TDS default (₹)", "type": "amount",
             "required": False},
            {"key": "sec194JDefault", "label": "Sec 194J – Professional fee TDS default (₹)",
             "type": "amount", "required": False},
        ]
    },
    {
        "clause": "35",
        "label": "Clause 35: Quantitative Details (Trading Concerns)",
        "part": "Part B",
        "fields": [
            {"key": "quantitativeApplicable", "label": "Quantitative details applicable?", "type": "yesno",
             "required": True},
            {"key": "openingStock", "label": "Opening Stock (Qty)", "type": "text", "required": False,
             "max_length": 50},
            {"key": "purchases", "label": "Purchases during year (Qty)", "type": "text", "required": False,
             "max_length": 50},
            {"key": "sales", "label": "Sales during year (Qty)", "type": "text", "required": False,
             "max_length": 50},
            {"key": "closingStock", "label": "Closing Stock (Qty)", "type": "text", "required": False,
             "max_length": 50},
            {"key": "shortage", "label": "Shortage/Excess (Qty)", "type": "text", "required": False,
             "max_length": 50},
        ]
    },
    {
        "clause": "36",
        "label": "Clause 36: Details of Deemed Dividend – Section 2(22)(e)",
        "part": "Part B",
        "fields": [
            {"key": "deemedDividend", "label": "Deemed dividend u/s 2(22)(e)?", "type": "yesno", "required": True},
            {"key": "deemedDividendAmount", "label": "Amount of deemed dividend (₹)", "type": "amount",
             "required": False},
        ]
    },
    {
        "clause": "36a",
        "label": "Clause 36A: Dividend paid on preference shares",
        "part": "Part B",
        "fields": [
            {"key": "prefDividend", "label": "Dividend paid on preference shares?", "type": "yesno",
             "required": True},
            {"key": "prefDividendAmount", "label": "Amount (₹)", "type": "amount", "required": False},
        ]
    },
    {
        "clause": "37",
        "label": "Clause 37: Cost Audit Report (if applicable)",
        "part": "Part B",
        "fields": [
            {"key": "costAuditApplicable", "label": "Cost audit under Companies Act applicable?",
             "type": "yesno", "required": True},
            {"key": "costAuditDate", "label": "Date of Cost Audit Report (DD/MM/YYYY)", "type": "date",
             "required": False},
        ]
    },
    {
        "clause": "38",
        "label": "Clause 38: Audit under Central Excise Act",
        "part": "Part B",
        "fields": [
            {"key": "exciseAuditApplicable", "label": "Audit under Central Excise?", "type": "yesno",
             "required": True},
            {"key": "exciseAuditDate", "label": "Date of Excise Audit Report (DD/MM/YYYY)", "type": "date",
             "required": False},
        ]
    },
    {
        "clause": "39",
        "label": "Clause 39: Accounting Ratios",
        "part": "Part B",
        "fields": [
            {"key": "grossProfit", "label": "Gross Profit (₹)", "type": "amount", "required": False},
            {"key": "turnover", "label": "Turnover / Gross Receipts (₹)", "type": "amount", "required": False},
            {"key": "netProfit", "label": "Net Profit (₹)", "type": "amount", "required": False},
            {"key": "stockInTrade", "label": "Closing Stock-in-Trade (₹)", "type": "amount", "required": False},
            {"key": "materialConsumed", "label": "Material consumed (₹)", "type": "amount", "required": False},
        ]
    },
    {
        "clause": "40",
        "label": "Clause 40: Demand/Refund in respect of Tax (other than IT)",
        "part": "Part B",
        "fields": [
            {"key": "demandRefundDetails", "label": "Demand/Refund under GST/Customs/Excise etc.",
             "type": "textarea", "required": False, "max_length": 1000},
            {"key": "demandAmount", "label": "Total Demand amount (₹)", "type": "amount", "required": False},
            {"key": "refundAmount", "label": "Total Refund amount (₹)", "type": "amount", "required": False},
        ]
    },
    {
        "clause": "41",
        "label": "Clause 41: Financial Statements in XBRL format?",
        "part": "Part B",
        "fields": [
            {"key": "xbrlApplicable", "label": "Financial statements filed in XBRL?", "type": "yesno",
             "required": True},
        ]
    },
    {
        "clause": "42",
        "label": "Clause 42: Notice / Order u/s 115VW",
        "part": "Part B",
        "fields": [
            {"key": "sec115VW_applicable", "label": "Any notice/order u/s 115VW?", "type": "yesno",
             "required": True},
        ]
    },
    {
        "clause": "43",
        "label": "Clause 43: Declaration by the Assessee",
        "part": "Part B",
        "fields": [
            {"key": "declaration_correct", "label": "I declare the information is correct and complete",
             "type": "yesno", "required": True},
            {"key": "declarer_name", "label": "Name of the person making declaration", "type": "text",
             "required": True, "max_length": 100},
            {"key": "declarer_designation", "label": "Designation / Capacity", "type": "combo",
             "required": True,
             "options": ["Proprietor", "Partner", "Director", "Karta (HUF)", "Managing Director",
                         "Company Secretary", "Authorized Signatory"]},
            {"key": "declaration_date", "label": "Date of Declaration (DD/MM/YYYY)", "type": "date",
             "required": True},
            {"key": "declaration_place", "label": "Place", "type": "text", "required": True, "max_length": 100},
        ]
    },
    {
        "clause": "44",
        "label": "Clause 44: Break-up of expenditure using GST",
        "part": "Part B",
        "fields": [
            {"key": "totalExpenditure", "label": "Total expenditure incurred during the year (₹)",
             "type": "amount", "required": False},
            {"key": "expenditureGSTRegistered", "label": "Expenditure to GST registered entities (₹)",
             "type": "amount", "required": False},
            {"key": "expenditureGSTUnregistered", "label": "Expenditure to GST unregistered entities (₹)",
             "type": "amount", "required": False},
            {"key": "expenditureComposition", "label": "Expenditure to composition dealers (₹)",
             "type": "amount", "required": False},
            {"key": "expenditureExempt", "label": "Expenditure for exempt/nil-rated supplies (₹)",
             "type": "amount", "required": False},
            {"key": "expenditureNotGST", "label": "Expenditure outside GST (₹)", "type": "amount",
             "required": False},
        ]
    },
]


def validate_3cd(data: dict) -> list[str]:
    errors = []

    # Clause 1
    c1 = data.get("clause_1", {})
    ok, msg = validate_required(c1.get("nameOfAssessee", ""), "Clause 1 – Name of Assessee")
    if not ok:
        errors.append(msg)

    # Clause 3
    c3 = data.get("clause_3", {})
    ok, msg = validate_pan(c3.get("pan", ""))
    if not ok:
        errors.append(f"Clause 3 – PAN: {msg}")

    # Clause 5
    c5 = data.get("clause_5", {})
    ok, msg = validate_required(c5.get("natureOfBusiness", ""), "Clause 5 – Nature of Business")
    if not ok:
        errors.append(msg)

    # Clause 7
    c7 = data.get("clause_7", {})
    ok, msg = validate_required(c7.get("methodOfAccounting", ""), "Clause 7 – Method of Accounting")
    if not ok:
        errors.append(msg)

    # Clause 14
    c14 = data.get("clause_14", {})
    ok, msg = validate_required(c14.get("depreciationMethod", ""), "Clause 14 – Depreciation Method")
    if not ok:
        errors.append(msg)

    # Clause 43
    c43 = data.get("clause_43", {})
    ok, msg = validate_required(c43.get("declarer_name", ""), "Clause 43 – Declarer Name")
    if not ok:
        errors.append(msg)
    ok, msg = validate_date(c43.get("declaration_date", ""), required=True)
    if not ok:
        errors.append(f"Clause 43 – Declaration Date: {msg}")

    return errors


def build_3cd_json(data: dict) -> dict:
    def get_clause(n):
        return data.get(f"clause_{n}", {})

    c1 = get_clause(1)
    c2 = get_clause(2)
    c3 = get_clause(3)
    c4 = get_clause(4)
    c5 = get_clause(5)
    c6 = get_clause(6)
    c7 = get_clause(7)
    c8 = get_clause(8)
    c9 = get_clause(9)
    c10 = get_clause(10)
    c11 = get_clause(11)
    c12 = get_clause(12)
    c13 = get_clause(13)
    c14 = get_clause(14)
    c15 = get_clause(15)
    c16 = get_clause(16)
    c17 = get_clause(17)
    c18 = get_clause(18)
    c19 = get_clause(19)
    c20 = get_clause(20)
    c21 = get_clause(21)
    c22 = get_clause(22)
    c23 = get_clause(23)
    c24 = get_clause(24)
    c24a = get_clause("24a")
    c25 = get_clause(25)
    c26 = get_clause(26)
    c27 = get_clause(27)
    c28 = get_clause(28)
    c29 = get_clause(29)
    c30 = get_clause(30)
    c30a = get_clause("30a")
    c30b = get_clause("30b")
    c30c = get_clause("30c")
    c31 = get_clause(31)
    c32 = get_clause(32)
    c33 = get_clause(33)
    c34 = get_clause(34)
    c34a = get_clause("34a")
    c35 = get_clause(35)
    c36 = get_clause(36)
    c36a = get_clause("36a")
    c37 = get_clause(37)
    c38 = get_clause(38)
    c39 = get_clause(39)
    c40 = get_clause(40)
    c41 = get_clause(41)
    c42 = get_clause(42)
    c43 = get_clause(43)
    c44 = get_clause(44)

    def amt(v):
        try:
            return float(str(v).replace(',', '')) if v else 0.0
        except (ValueError, TypeError):
            return 0.0

    return {
        "formType": "3CD",
        "version": "1.0",
        "partA": {
            "clause1_nameOfAssessee": c1.get("nameOfAssessee", "").strip(),
            "clause2_address": c2.get("address", "").strip(),
            "clause3_pan": c3.get("pan", "").upper().strip(),
            "clause4_indirectTax": {
                "liableForIndirectTax": c4.get("liableForIndirectTax", ""),
                "gstin": c4.get("gstin", "").upper().strip(),
                "gstRegistrationDate": format_date_for_portal(c4.get("gstRegistrationDate", "")),
                "otherDetails": c4.get("indirectTaxDetails", "").strip(),
            },
            "clause5_businessNature": {
                "natureOfBusiness": c5.get("natureOfBusiness", "").strip(),
                "businessCode": c5.get("businessCode", "").strip(),
                "description": c5.get("businessDescription", "").strip(),
            },
            "clause6_booksOfAccounts": {
                "typeOfBooks": c6.get("booksType", "").strip(),
                "addressWhereMaintained": c6.get("booksAddress", "").strip(),
                "listOfBooksExamined": c6.get("booksExamined", "").strip(),
            },
            "clause7_methodOfAccounting": {
                "method": c7.get("methodOfAccounting", "").strip(),
                "changeInMethod": c7.get("changeInMethod", ""),
                "effectOfChange": amt(c7.get("effectOfChange", 0)),
            },
            "clause8_stockValuation": {
                "method": c8.get("stockValuationMethod", "").strip(),
                "changeInMethod": c8.get("changeInValuation", ""),
                "deviationFromAS2": c8.get("deviationFromAS2", ""),
                "deviationDetails": c8.get("deviationDetails", "").strip(),
            },
        },
        "partB": {
            "clause9_section145A": {
                "applicable": c9.get("sec145AApplicable", ""),
                "deviation": c9.get("deviationFromSec145A", ""),
                "amount": amt(c9.get("amountOfDeviation", 0)),
            },
            "clause10_sec145ADisallowance": amt(c10.get("sec145ADisallowance", 0)),
            "clause11_debitedToPnL": {
                "capitalExpenditure": amt(c11.get("capitalExpDebited", 0)),
                "personalExpenditure": amt(c11.get("personalExpDebited", 0)),
                "advertisementPolitical": amt(c11.get("advertisingDebited", 0)),
                "clubEntranceFee": amt(c11.get("expenditureAtClub", 0)),
                "clubFacility": amt(c11.get("expenditureAtClubFacility", 0)),
                "penaltyFines": amt(c11.get("penaltyFines", 0)),
                "otherDetails": c11.get("otherAmountsDebited", "").strip(),
            },
            "clause12_presumptiveTax": {
                "applicable": c12.get("presumptiveTaxApplicable", ""),
                "sec44AD": amt(c12.get("sec44AD", 0)),
                "sec44ADA": amt(c12.get("sec44ADA", 0)),
                "sec44AE": amt(c12.get("sec44AE", 0)),
            },
            "clause13_sec145B": {
                "applicable": c13.get("specifiedPersonApplicable", ""),
                "details": c13.get("sec145BDetails", "").strip(),
            },
            "clause14_depreciation": {
                "method": c14.get("depreciationMethod", "").strip(),
                "asPerBooks": amt(c14.get("depreciationAsPerBooks", 0)),
                "asPerIncomeTax": amt(c14.get("depreciationAsPerIT", 0)),
                "excess": amt(c14.get("excessDepreciation", 0)),
            },
            "clause15_deductions": {
                "sec33AB": amt(c15.get("sec33AB", 0)),
                "sec33ABA": amt(c15.get("sec33ABA", 0)),
                "sec35_1_i": amt(c15.get("sec35i", 0)),
                "sec35_1_ii": amt(c15.get("sec35ii", 0)),
                "sec35_1_iia": amt(c15.get("sec35iia", 0)),
                "sec35_1_iii": amt(c15.get("sec35iii", 0)),
                "sec35_1_iv": amt(c15.get("sec35iv", 0)),
                "sec35_2AA": amt(c15.get("sec352AA", 0)),
            },
            "clause16_bonusPFGratuity": {
                "bonusPaid": amt(c16.get("bonusActualPaid", 0)),
                "bonusPaymentDate": format_date_for_portal(c16.get("bonusActualPaymentDate", "")),
                "pfContribution": amt(c16.get("pfEmployerContribution", 0)),
                "pfPaymentDate": format_date_for_portal(c16.get("pfPaymentDate", "")),
                "gratuityContribution": amt(c16.get("gratuityFundContribution", 0)),
            },
            "clause17_otherFunds": {
                "recognisedPF": amt(c17.get("recognisedPFContribution", 0)),
                "recognisedPFPaymentDate": format_date_for_portal(c17.get("recognisedPFPaymentDate", "")),
                "esic": amt(c17.get("esicContribution", 0)),
                "esicPaymentDate": format_date_for_portal(c17.get("esicPaymentDate", "")),
            },
            "clause18_amountsDebited": {
                "amountChargeableSec28": amt(c18.get("amountChargeable", 0)),
                "incomeTaxProvision": amt(c18.get("companiesActProvision", 0)),
            },
            "clause19_sec36Deductions": {
                "sec36_1_i": amt(c19.get("sec36_1_i", 0)),
                "sec36_1_ia": amt(c19.get("sec36_1_ia", 0)),
                "sec36_1_ii": amt(c19.get("sec36_1_ii", 0)),
                "sec36_1_iii": amt(c19.get("sec36_1_iii", 0)),
                "sec36_1_iv": amt(c19.get("sec36_1_iv", 0)),
                "sec36_1_v": amt(c19.get("sec36_1_v", 0)),
                "sec36_1_vi": amt(c19.get("sec36_1_vi", 0)),
                "sec36_1_vii": amt(c19.get("sec36_1_vii", 0)),
                "sec36_1_viia": amt(c19.get("sec36_1_viia", 0)),
                "sec36_1_ix": amt(c19.get("sec36_1_ix", 0)),
            },
            "clause20_sec37": {
                "generalExpenses": amt(c20.get("generalExpenses", 0)),
                "disallowedCapitalPersonal": amt(c20.get("capitalExpDisallowed", 0)),
            },
            "clause21_disallowances": {
                "sec40_a_ia": amt(c21.get("sec40a_ia", 0)),
                "sec40_a_ic": amt(c21.get("sec40a_ic", 0)),
                "sec40_a_ii": amt(c21.get("sec40a_ii", 0)),
                "sec40_a_iii": amt(c21.get("sec40a_iii", 0)),
                "sec40A_2": amt(c21.get("sec40A2", 0)),
                "sec40A_3": amt(c21.get("sec40A3", 0)),
                "sec40A_3a": amt(c21.get("sec40A3a", 0)),
                "sec43B_a": amt(c21.get("sec43B_a", 0)),
                "sec43B_b": amt(c21.get("sec43B_b", 0)),
                "sec43B_c": amt(c21.get("sec43B_c", 0)),
                "sec43B_d": amt(c21.get("sec43B_d", 0)),
                "sec43B_e": amt(c21.get("sec43B_e", 0)),
                "sec43B_f": amt(c21.get("sec43B_f", 0)),
            },
            "clause22_sec43CA": {
                "applicable": c22.get("sec43CA_applicable", ""),
                "amount": amt(c22.get("sec43CA_amount", 0)),
            },
            "clause23_sec41": {
                "amount": amt(c23.get("sumChargeable", 0)),
                "details": c23.get("sec41_details", "").strip(),
            },
            "clause24_loansDeposits": {
                "sec269SS_cash": amt(c24.get("loanTakenCash", 0)),
                "sec269T_cash": amt(c24.get("loanRepaidCash", 0)),
                "sec269SS_details": c24.get("sec269SS_details", "").strip(),
                "sec269T_details": c24.get("sec269T_details", "").strip(),
            },
            "clause24a_tdsDefault": {
                "tdsNotDeposited": amt(c24a.get("tdsDefault", 0)),
                "tcsNotDeposited": amt(c24a.get("tcsDefault", 0)),
            },
            "clause25_priorPeriod": {
                "exists": c25.get("priorPeriodItems", ""),
                "amount": amt(c25.get("priorPeriodAmount", 0)),
                "details": c25.get("priorPeriodDetails", "").strip(),
            },
            "clause26_sec269SS": {
                "contravention": c26.get("sec269SS_violation", ""),
                "amount": amt(c26.get("sec269SS_amount", 0)),
            },
            "clause27_sec269T": {
                "contravention": c27.get("sec269T_violation", ""),
                "amount": amt(c27.get("sec269T_amount", 0)),
            },
            "clause28_bfLosses": {
                "amount": amt(c28.get("bfLoss", 0)),
                "details": c28.get("bfLossDetails", "").strip(),
            },
            "clause29_sec32AC": {
                "applicable": c29.get("sec32AC_applicable", ""),
                "amount": amt(c29.get("sec32AC_amount", 0)),
            },
            "clause30_relatedParty": {
                "amount": amt(c30.get("relatedPartyPayments", 0)),
                "details": c30.get("relatedPartyDetails", "").strip(),
            },
            "clause30a_transferPricing": {
                "applicable": c30a.get("tpApplicable", ""),
                "primaryAdjustment": amt(c30a.get("tpAdjustmentAmount", 0)),
            },
            "clause30b_sec92CE": {
                "applicable": c30b.get("sec92CE_applicable", ""),
                "amount": amt(c30b.get("sec92CE_amount", 0)),
            },
            "clause30c_GAAR": {
                "applicable": c30c.get("gaarApplicable", ""),
                "details": c30c.get("gaarDetails", "").strip(),
            },
            "clause31_loansBankingChannel": {
                "accepted": amt(c31.get("loanAcceptedBanking", 0)),
                "repaid": amt(c31.get("loanRepaidBanking", 0)),
            },
            "clause32_otherLawAudit": {
                "conducted": c32.get("auditUnderOtherLaw", ""),
                "act": c32.get("otherAuditAct", "").strip(),
                "reportDate": format_date_for_portal(c32.get("otherAuditDate", "")),
            },
            "clause33_exemptIncome": {
                "details": c33.get("exemptIncome", "").strip(),
                "amount": amt(c33.get("exemptIncomeAmount", 0)),
            },
            "clause34_tdsCompliance": {
                "tdsDeducted": amt(c34.get("tdsDeductedAmount", 0)),
                "tdsDeposited": amt(c34.get("tdsDepositedAmount", 0)),
                "tcsCollected": amt(c34.get("tcsCollectedAmount", 0)),
                "tcsDeposited": amt(c34.get("tcsDepositedAmount", 0)),
                "defaultDetails": c34.get("tdsDefault_34", "").strip(),
                "form15G15HReceived": c34.get("form15G15H", ""),
                "form15G15HAmount": amt(c34.get("form15GAmount", 0)),
            },
            "clause34a_tdsSectionWise": {
                "sec194": amt(c34a.get("sec194Default", 0)),
                "sec194A": amt(c34a.get("sec194ADefault", 0)),
                "sec194C": amt(c34a.get("sec194CDefault", 0)),
                "sec194H": amt(c34a.get("sec194HDefault", 0)),
                "sec194I": amt(c34a.get("sec194IDefault", 0)),
                "sec194J": amt(c34a.get("sec194JDefault", 0)),
            },
            "clause35_quantitative": {
                "applicable": c35.get("quantitativeApplicable", ""),
                "openingStock": c35.get("openingStock", "").strip(),
                "purchases": c35.get("purchases", "").strip(),
                "sales": c35.get("sales", "").strip(),
                "closingStock": c35.get("closingStock", "").strip(),
                "shortage": c35.get("shortage", "").strip(),
            },
            "clause36_deemedDividend": {
                "exists": c36.get("deemedDividend", ""),
                "amount": amt(c36.get("deemedDividendAmount", 0)),
            },
            "clause36a_preferenceDiv": {
                "paid": c36a.get("prefDividend", ""),
                "amount": amt(c36a.get("prefDividendAmount", 0)),
            },
            "clause37_costAudit": {
                "applicable": c37.get("costAuditApplicable", ""),
                "reportDate": format_date_for_portal(c37.get("costAuditDate", "")),
            },
            "clause38_exciseAudit": {
                "applicable": c38.get("exciseAuditApplicable", ""),
                "reportDate": format_date_for_portal(c38.get("exciseAuditDate", "")),
            },
            "clause39_accountingRatios": {
                "grossProfit": amt(c39.get("grossProfit", 0)),
                "turnover": amt(c39.get("turnover", 0)),
                "netProfit": amt(c39.get("netProfit", 0)),
                "closingStock": amt(c39.get("stockInTrade", 0)),
                "materialConsumed": amt(c39.get("materialConsumed", 0)),
            },
            "clause40_demandRefund": {
                "details": c40.get("demandRefundDetails", "").strip(),
                "demandAmount": amt(c40.get("demandAmount", 0)),
                "refundAmount": amt(c40.get("refundAmount", 0)),
            },
            "clause41_xbrl": c41.get("xbrlApplicable", ""),
            "clause42_sec115VW": c42.get("sec115VW_applicable", ""),
            "clause43_declaration": {
                "declarationCorrect": c43.get("declaration_correct", ""),
                "nameOfDeclarer": c43.get("declarer_name", "").strip(),
                "designation": c43.get("declarer_designation", "").strip(),
                "dateOfDeclaration": format_date_for_portal(c43.get("declaration_date", "")),
                "place": c43.get("declaration_place", "").strip(),
            },
            "clause44_gstExpenditure": {
                "totalExpenditure": amt(c44.get("totalExpenditure", 0)),
                "toGSTRegistered": amt(c44.get("expenditureGSTRegistered", 0)),
                "toGSTUnregistered": amt(c44.get("expenditureGSTUnregistered", 0)),
                "toCompositionDealers": amt(c44.get("expenditureComposition", 0)),
                "exemptNilRated": amt(c44.get("expenditureExempt", 0)),
                "outsideGST": amt(c44.get("expenditureNotGST", 0)),
            },
        }
    }
