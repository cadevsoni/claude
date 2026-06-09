"""
Reusable custom widgets for Tax Audit Tool
"""
from PyQt5.QtWidgets import (QWidget, QLabel, QLineEdit, QTextEdit, QComboBox,
                              QHBoxLayout, QVBoxLayout, QFrame, QPushButton,
                              QCheckBox, QSizePolicy)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QColor
import re


class FieldWidget(QWidget):
    """A labeled field widget with validation support."""
    value_changed = pyqtSignal()

    def __init__(self, field_def: dict, parent=None):
        super().__init__(parent)
        self.field_def = field_def
        self.field_type = field_def.get("type", "text")
        self.required = field_def.get("required", False)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 2, 0, 2)
        layout.setSpacing(2)

        # Label row
        label_row = QHBoxLayout()
        label = QLabel(self.field_def.get("label", ""))
        label.setObjectName("fieldLabel")
        label.setWordWrap(True)
        label_row.addWidget(label)

        if self.required:
            req_label = QLabel(" *")
            req_label.setObjectName("mandatory")
            req_label.setStyleSheet("color: #C62828; font-weight: bold;")
            label_row.addWidget(req_label)

        label_row.addStretch()
        layout.addLayout(label_row)

        # Input widget
        self.input_widget = self._create_input()
        layout.addWidget(self.input_widget)

        # Error label
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: #C62828; font-size: 8pt;")
        self.error_label.hide()
        layout.addWidget(self.error_label)

    def _create_input(self):
        ft = self.field_type

        if ft in ("text", "pan", "gstin", "ay", "pincode", "mobile", "email", "ifsc"):
            widget = QLineEdit()
            widget.setMaxLength(self.field_def.get("max_length", 200))
            if ft == "pan":
                widget.setPlaceholderText("e.g. ABCDE1234F")
                widget.textChanged.connect(lambda t: widget.setText(t.upper()) if t != t.upper() else None)
            elif ft == "ay":
                widget.setPlaceholderText("e.g. 2024-25")
            elif ft == "date":
                widget.setPlaceholderText("DD/MM/YYYY")
            elif ft == "gstin":
                widget.setPlaceholderText("e.g. 27ABCDE1234F1Z5")
                widget.textChanged.connect(lambda t: widget.setText(t.upper()) if t != t.upper() else None)
            widget.textChanged.connect(lambda: self.value_changed.emit())
            return widget

        if ft == "date":
            widget = QLineEdit()
            widget.setPlaceholderText("DD/MM/YYYY")
            widget.setMaxLength(10)
            widget.textChanged.connect(lambda: self.value_changed.emit())
            return widget

        if ft == "textarea":
            widget = QTextEdit()
            widget.setMaximumHeight(80)
            widget.setAcceptRichText(False)
            widget.textChanged.connect(lambda: self.value_changed.emit())
            return widget

        if ft == "combo":
            widget = QComboBox()
            widget.addItem("")
            for opt in self.field_def.get("options", []):
                widget.addItem(opt)
            widget.currentTextChanged.connect(lambda: self.value_changed.emit())
            return widget

        if ft == "yesno":
            widget = QComboBox()
            widget.addItems(["", "Yes", "No"])
            widget.currentTextChanged.connect(lambda: self.value_changed.emit())
            return widget

        if ft == "amount":
            widget = QLineEdit()
            widget.setPlaceholderText("0.00")
            widget.textChanged.connect(lambda: self.value_changed.emit())
            return widget

        # fallback
        widget = QLineEdit()
        widget.textChanged.connect(lambda: self.value_changed.emit())
        return widget

    def get_value(self) -> str:
        ft = self.field_type
        if ft == "textarea":
            return self.input_widget.toPlainText().strip()
        elif ft in ("combo", "yesno"):
            return self.input_widget.currentText()
        else:
            return self.input_widget.text().strip()

    def set_value(self, value: str):
        ft = self.field_type
        if ft == "textarea":
            self.input_widget.setPlainText(str(value))
        elif ft in ("combo", "yesno"):
            idx = self.input_widget.findText(str(value))
            if idx >= 0:
                self.input_widget.setCurrentIndex(idx)
        else:
            self.input_widget.setText(str(value))

    def set_error(self, message: str):
        if message:
            self.error_label.setText(message)
            self.error_label.show()
            if hasattr(self.input_widget, 'setProperty'):
                self.input_widget.setProperty("error", "true")
                self.input_widget.style().unpolish(self.input_widget)
                self.input_widget.style().polish(self.input_widget)
        else:
            self.error_label.hide()
            if hasattr(self.input_widget, 'setProperty'):
                self.input_widget.setProperty("error", "false")
                self.input_widget.style().unpolish(self.input_widget)
                self.input_widget.style().polish(self.input_widget)

    def clear_error(self):
        self.set_error("")


class SectionPanel(QWidget):
    """Collapsible section panel."""
    def __init__(self, title: str, parent=None):
        super().__init__(parent)
        self._collapsed = False
        self._setup_ui(title)

    def _setup_ui(self, title: str):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 4, 0, 4)
        layout.setSpacing(0)

        # Header button
        self.header_btn = QPushButton(f"▼  {title}")
        self.header_btn.setStyleSheet("""
            QPushButton {
                background-color: #E3F2FD;
                color: #1565C0;
                border: 1px solid #90CAF9;
                border-radius: 4px;
                padding: 6px 12px;
                font-weight: bold;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #BBDEFB;
            }
        """)
        self.header_btn.clicked.connect(self._toggle)
        layout.addWidget(self.header_btn)

        # Content widget
        self.content_widget = QWidget()
        content_layout = QVBoxLayout(self.content_widget)
        content_layout.setContentsMargins(8, 8, 8, 8)
        self.content_layout = content_layout
        layout.addWidget(self.content_widget)

    def _toggle(self):
        self._collapsed = not self._collapsed
        self.content_widget.setVisible(not self._collapsed)
        title = self.header_btn.text()
        if self._collapsed:
            self.header_btn.setText(title.replace("▼", "▶"))
        else:
            self.header_btn.setText(title.replace("▶", "▼"))

    def add_widget(self, widget: QWidget):
        self.content_layout.addWidget(widget)

    def add_layout(self, layout):
        self.content_layout.addLayout(layout)


class Separator(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.HLine)
        self.setFrameShadow(QFrame.Sunken)
        self.setStyleSheet("color: #BDBDBD;")


class InfoBanner(QWidget):
    """Informational / error banner."""
    def __init__(self, message: str = "", banner_type: str = "info", parent=None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 6, 8, 6)
        self.label = QLabel(message)
        self.label.setWordWrap(True)
        layout.addWidget(self.label)
        self.set_type(banner_type)

    def set_type(self, banner_type: str):
        colors = {
            "info": ("background-color: #E3F2FD; border: 1px solid #90CAF9; border-radius: 4px;",
                     "color: #1565C0;"),
            "error": ("background-color: #FFEBEE; border: 1px solid #EF9A9A; border-radius: 4px;",
                      "color: #C62828;"),
            "success": ("background-color: #E8F5E9; border: 1px solid #A5D6A7; border-radius: 4px;",
                        "color: #2E7D32;"),
            "warning": ("background-color: #FFF8E1; border: 1px solid #FFE082; border-radius: 4px;",
                        "color: #F57F17;"),
        }
        style, label_style = colors.get(banner_type, colors["info"])
        self.setStyleSheet(style)
        self.label.setStyleSheet(label_style)

    def set_message(self, msg: str, banner_type: str = "info"):
        self.label.setText(msg)
        self.set_type(banner_type)
        self.setVisible(bool(msg))
