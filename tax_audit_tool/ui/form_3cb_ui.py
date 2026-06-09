"""
Form 3CB UI
"""
from ui.form_base import FormBase
from json_builder.schema_3cb import FORM_3CB_FIELDS, validate_3cb, build_3cb_json


class Form3CBPage(FormBase):
    FORM_TYPE = "3CB"

    def _build_form(self):
        for section_key, section_def in FORM_3CB_FIELDS.items():
            self._add_section(
                section_def["label"],
                section_def["fields"],
                section_data_key=section_key
            )

    def validate_form(self) -> list:
        data = self.get_form_data()
        return validate_3cb(data)

    def build_json(self, data: dict) -> dict:
        return build_3cb_json(data)
