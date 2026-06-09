"""
Base class for all tax form pages.
"""
import json
import os
from datetime import datetime
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                              QScrollArea, QLabel, QFileDialog, QMessageBox,
                              QGridLayout, QGroupBox)
from PyQt5.QtCore import Qt
from ui.widgets import FieldWidget, SectionPanel, InfoBanner


class FormBase(QWidget):
    """Base class providing common save/load/generate functionality."""

    FORM_TYPE = ""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._field_widgets: dict[str, FieldWidget] = {}
        self._setup_base_ui()

    def _setup_base_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)
        main_layout.setSpacing(6)

        # Banner
        self.banner = InfoBanner("", "info")
        self.banner.hide()
        main_layout.addWidget(self.banner)

        # Scroll area for form content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self.form_container = QWidget()
        self.form_layout = QVBoxLayout(self.form_container)
        self.form_layout.setContentsMargins(4, 4, 4, 4)
        self.form_layout.setSpacing(8)

        # Build form-specific content
        self._build_form()
        self.form_layout.addStretch()

        scroll.setWidget(self.form_container)
        main_layout.addWidget(scroll, 1)

        # Action bar
        action_bar = self._build_action_bar()
        main_layout.addWidget(action_bar)

    def _build_action_bar(self) -> QWidget:
        bar = QWidget()
        bar.setStyleSheet("background-color: #E8EAF6; border-top: 1px solid #C5CAE9; padding: 4px;")
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(8, 6, 8, 6)

        btn_load = QPushButton("📂  Load Draft")
        btn_load.setObjectName("btnSecondary")
        btn_load.setToolTip("Load a previously saved draft")
        btn_load.clicked.connect(self.load_draft)
        layout.addWidget(btn_load)

        btn_save = QPushButton("💾  Save Draft")
        btn_save.setObjectName("btnSecondary")
        btn_save.setToolTip("Save current data as draft")
        btn_save.clicked.connect(self.save_draft)
        layout.addWidget(btn_save)

        btn_clear = QPushButton("🗑  Clear Form")
        btn_clear.setObjectName("btnDanger")
        btn_clear.clicked.connect(self.clear_form)
        layout.addWidget(btn_clear)

        layout.addStretch()

        btn_validate = QPushButton("✔  Validate")
        btn_validate.setToolTip("Validate all fields without generating JSON")
        btn_validate.clicked.connect(self.validate_only)
        layout.addWidget(btn_validate)

        btn_generate = QPushButton("📄  Generate JSON")
        btn_generate.setObjectName("btnSuccess")
        btn_generate.setToolTip("Validate and export final JSON file")
        btn_generate.clicked.connect(self.generate_json)
        layout.addWidget(btn_generate)

        return bar

    def _build_form(self):
        """Override in subclass to build form fields."""
        pass

    def _add_section(self, title: str, fields: list, section_data_key: str = None) -> SectionPanel:
        panel = SectionPanel(title)
        grid = QGridLayout()
        grid.setColumnStretch(1, 1)
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(6)

        for i, field_def in enumerate(fields):
            key = field_def.get("key", "")
            storage_key = f"{section_data_key}.{key}" if section_data_key else key
            fw = FieldWidget(field_def)
            self._field_widgets[storage_key] = fw
            grid.addWidget(fw, i, 0, 1, 2)

        panel.add_layout(grid)
        self.form_layout.addWidget(panel)
        return panel

    def _get_all_data(self) -> dict:
        """Collect data from all field widgets, nested by section."""
        data = {}
        for storage_key, fw in self._field_widgets.items():
            parts = storage_key.split(".", 1)
            if len(parts) == 2:
                section, key = parts
                if section not in data:
                    data[section] = {}
                data[section][key] = fw.get_value()
            else:
                data[storage_key] = fw.get_value()
        return data

    def _set_all_data(self, data: dict):
        """Populate all field widgets from nested dict."""
        for storage_key, fw in self._field_widgets.items():
            parts = storage_key.split(".", 1)
            if len(parts) == 2:
                section, key = parts
                value = data.get(section, {}).get(key, "")
            else:
                value = data.get(storage_key, "")
            fw.set_value(str(value) if value else "")
            fw.clear_error()

    def get_form_data(self) -> dict:
        """Return collected data ready for JSON builder. Override if needed."""
        return self._get_all_data()

    def validate_form(self) -> list[str]:
        """Override in subclass to return list of error strings."""
        return []

    def build_json(self, data: dict) -> dict:
        """Override in subclass to return final JSON dict."""
        return {}

    def validate_only(self):
        errors = self.validate_form()
        if errors:
            self.banner.set_message(
                "Validation errors:\n• " + "\n• ".join(errors), "error"
            )
            self.banner.show()
        else:
            self.banner.set_message("All fields validated successfully!", "success")
            self.banner.show()

    def generate_json(self):
        errors = self.validate_form()
        if errors:
            self.banner.set_message(
                f"Cannot generate JSON. Fix {len(errors)} error(s):\n• " + "\n• ".join(errors), "error"
            )
            self.banner.show()
            return

        data = self.get_form_data()
        json_output = self.build_json(data)

        # Suggest filename
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_name = f"Form_{self.FORM_TYPE}_{ts}.json"

        path, _ = QFileDialog.getSaveFileName(
            self, f"Export Form {self.FORM_TYPE} JSON", default_name,
            "JSON Files (*.json);;All Files (*)"
        )
        if not path:
            return

        try:
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(json_output, f, indent=2, ensure_ascii=False)
            self.banner.set_message(
                f"JSON exported successfully:\n{path}", "success"
            )
            self.banner.show()
            QMessageBox.information(self, "Export Successful",
                                    f"Form {self.FORM_TYPE} JSON exported to:\n{path}")
        except Exception as e:
            QMessageBox.critical(self, "Export Failed", str(e))

    def save_draft(self):
        data = self.get_form_data()
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_name = f"Draft_Form_{self.FORM_TYPE}_{ts}.json"

        path, _ = QFileDialog.getSaveFileName(
            self, "Save Draft", default_name,
            "JSON Files (*.json);;All Files (*)"
        )
        if not path:
            return

        try:
            with open(path, 'w', encoding='utf-8') as f:
                json.dump({"__draft__": True, "__form__": self.FORM_TYPE, "data": data},
                          f, indent=2, ensure_ascii=False)
            self.banner.set_message(f"Draft saved to: {path}", "success")
            self.banner.show()
        except Exception as e:
            QMessageBox.critical(self, "Save Failed", str(e))

    def load_draft(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Load Draft", "",
            "JSON Files (*.json);;All Files (*)"
        )
        if not path:
            return

        try:
            with open(path, 'r', encoding='utf-8') as f:
                obj = json.load(f)

            # Support both draft format and direct data
            if isinstance(obj, dict) and obj.get("__draft__"):
                form_type = obj.get("__form__", "")
                if form_type and form_type != self.FORM_TYPE:
                    reply = QMessageBox.question(
                        self, "Form Mismatch",
                        f"This draft is for Form {form_type}, but you have Form {self.FORM_TYPE} open. Load anyway?",
                        QMessageBox.Yes | QMessageBox.No
                    )
                    if reply != QMessageBox.Yes:
                        return
                data = obj.get("data", {})
            else:
                data = obj

            self._set_all_data(data)
            self.banner.set_message("Draft loaded successfully.", "success")
            self.banner.show()
        except Exception as e:
            QMessageBox.critical(self, "Load Failed", str(e))

    def clear_form(self):
        reply = QMessageBox.question(
            self, "Clear Form",
            "Clear all entered data? This cannot be undone.",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply != QMessageBox.Yes:
            return
        for fw in self._field_widgets.values():
            fw.set_value("")
            fw.clear_error()
        self.banner.hide()
