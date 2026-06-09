"""
Form 3CA UI
"""
from ui.form_base import FormBase
from json_builder.schema_3ca import FORM_3CA_FIELDS, validate_3ca, build_3ca_json


class Form3CAPage(FormBase):
    FORM_TYPE = "3CA"

    def _build_form(self):
        for section_key, section_def in FORM_3CA_FIELDS.items():
            self._add_section(
                section_def["label"],
                section_def["fields"],
                section_data_key=section_key
            )

    def validate_form(self) -> list:
        data = self.get_form_data()
        return validate_3ca(data)

    def build_json(self, data: dict) -> dict:
        return build_3ca_json(data)
