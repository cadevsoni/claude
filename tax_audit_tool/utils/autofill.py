"""
Auto-fill helper: propagates assessee details from one form to another.
"""


def copy_assessee_details(source_form, target_forms: list):
    """
    Copy assessee name and PAN from source form to target forms.
    source_form: FormBase instance (3CA or 3CB)
    target_forms: list of FormBase instances to receive data
    """
    src_data = source_form._get_all_data()
    assessee = src_data.get("assessee", {})

    name = assessee.get("name", "")
    pan = assessee.get("pan", "")
    address = assessee.get("address", "")
    ay = assessee.get("assessmentYear", "")

    for target in target_forms:
        # For Form 3CD
        if hasattr(target, 'FORM_TYPE') and target.FORM_TYPE == "3CD":
            if "clause_1.nameOfAssessee" in target._field_widgets and name:
                target._field_widgets["clause_1.nameOfAssessee"].set_value(name)
            if "clause_3.pan" in target._field_widgets and pan:
                target._field_widgets["clause_3.pan"].set_value(pan)
            if "clause_2.address" in target._field_widgets and address:
                target._field_widgets["clause_2.address"].set_value(address)
        else:
            # 3CA -> 3CB or vice versa
            tgt_data = target._get_all_data()
            if "assessee" not in tgt_data:
                continue
            if name and "assessee.name" in target._field_widgets:
                target._field_widgets["assessee.name"].set_value(name)
            if pan and "assessee.pan" in target._field_widgets:
                target._field_widgets["assessee.pan"].set_value(pan)
            if address and "assessee.address" in target._field_widgets:
                target._field_widgets["assessee.address"].set_value(address)
            if ay and "assessee.assessmentYear" in target._field_widgets:
                target._field_widgets["assessee.assessmentYear"].set_value(ay)
