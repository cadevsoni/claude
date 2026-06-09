"""
Main Application Window
"""
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                              QTabWidget, QPushButton, QLabel, QStatusBar,
                              QMenuBar, QMenu, QAction, QMessageBox, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon

from ui.form_3ca_ui import Form3CAPage
from ui.form_3cb_ui import Form3CBPage
from ui.form_3cd_ui import Form3CDPage
from utils.autofill import copy_assessee_details


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tax Audit Tool — Forms 3CA / 3CB / 3CD")
        self.setMinimumSize(1000, 720)
        self.resize(1200, 800)
        self._setup_ui()
        self._setup_menu()
        self._setup_statusbar()

    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Header banner
        header = self._build_header()
        layout.addWidget(header)

        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        self.tabs.setTabPosition(QTabWidget.North)

        self.form_3ca = Form3CAPage()
        self.form_3cb = Form3CBPage()
        self.form_3cd = Form3CDPage()

        self.tabs.addTab(self.form_3ca, "  Form 3CA  ")
        self.tabs.addTab(self.form_3cb, "  Form 3CB  ")
        self.tabs.addTab(self.form_3cd, "  Form 3CD  ")

        self.tabs.setTabToolTip(0, "Form 3CA – For entities audited under other laws (Companies Act etc.)")
        self.tabs.setTabToolTip(1, "Form 3CB – For entities audited only under Income Tax Act")
        self.tabs.setTabToolTip(2, "Form 3CD – Statement of Particulars (All 44 Clauses)")

        self.tabs.currentChanged.connect(self._on_tab_changed)
        layout.addWidget(self.tabs, 1)

    def _build_header(self) -> QWidget:
        header = QWidget()
        header.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #0D47A1, stop:1 #1565C0);
        """)
        layout = QHBoxLayout(header)
        layout.setContentsMargins(16, 10, 16, 10)

        emblem = QLabel("🏛")
        emblem.setStyleSheet("font-size: 24pt; color: white;")
        layout.addWidget(emblem)

        title_layout = QVBoxLayout()
        title = QLabel("Income Tax Audit Tool")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: white;")
        subtitle = QLabel("Portal-Compliant JSON Generator — Forms 3CA, 3CB & 3CD  |  Offline Mode")
        subtitle.setStyleSheet("font-size: 9pt; color: #BBDEFB;")
        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        layout.addLayout(title_layout)

        layout.addStretch()

        badge = QLabel("AY 2024-25")
        badge.setStyleSheet("""
            background-color: #FFC107;
            color: #333333;
            border-radius: 10px;
            padding: 3px 10px;
            font-weight: bold;
            font-size: 9pt;
        """)
        layout.addWidget(badge)

        return header

    def _setup_menu(self):
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("File")

        act_new = QAction("New / Clear All Forms", self)
        act_new.setShortcut("Ctrl+N")
        act_new.triggered.connect(self._clear_all)
        file_menu.addAction(act_new)

        file_menu.addSeparator()

        act_autofill = QAction("Auto-fill 3CD from 3CA/3CB Assessee Details", self)
        act_autofill.triggered.connect(self._autofill_3cd)
        file_menu.addAction(act_autofill)

        file_menu.addSeparator()

        act_exit = QAction("Exit", self)
        act_exit.setShortcut("Ctrl+Q")
        act_exit.triggered.connect(self.close)
        file_menu.addAction(act_exit)

        # Help menu
        help_menu = menubar.addMenu("Help")

        act_about = QAction("About", self)
        act_about.triggered.connect(self._show_about)
        help_menu.addAction(act_about)

        act_guide = QAction("Quick Guide", self)
        act_guide.triggered.connect(self._show_guide)
        help_menu.addAction(act_guide)

    def _setup_statusbar(self):
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)
        self.statusbar.showMessage(
            "Ready  |  Select a form tab and fill in the required fields  |  All data processed locally"
        )

    def _on_tab_changed(self, idx: int):
        names = {0: "Form 3CA (Section 44AB – Audited under other law)",
                 1: "Form 3CB (Section 44AB – Audited under Income Tax only)",
                 2: "Form 3CD (Statement of Particulars – 44 Clauses)"}
        self.statusbar.showMessage(f"Active: {names.get(idx, '')}")

    def _clear_all(self):
        reply = QMessageBox.question(
            self, "Clear All Forms",
            "Clear all data in all forms? This cannot be undone.",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            for form in (self.form_3ca, self.form_3cb, self.form_3cd):
                for fw in form._field_widgets.values():
                    fw.set_value("")
                    fw.clear_error()
                form.banner.hide()
            self.statusbar.showMessage("All forms cleared.")

    def _show_about(self):
        QMessageBox.about(self, "About Tax Audit Tool",
            "<b>Tax Audit Tool v1.0</b><br>"
            "Income Tax Portal – Compliant JSON Generator<br>"
            "Forms: 3CA | 3CB | 3CD<br><br>"
            "Works completely <b>offline</b>. No external API calls.<br>"
            "JSON output matches Income Tax e-Filing portal schema.<br><br>"
            "For CA use – Assessment Year 2024-25<br>"
            "<i>Based on ICAI / Income Tax Act specifications.</i>")

    def _autofill_3cd(self):
        current_idx = self.tabs.currentIndex()
        if current_idx == 0:
            source = self.form_3ca
        else:
            source = self.form_3cb
        copy_assessee_details(source, [self.form_3cd])
        QMessageBox.information(self, "Auto-fill",
                                "Assessee details copied to Form 3CD (Clauses 1, 2, 3).")

    def _show_guide(self):
        QMessageBox.information(self, "Quick Guide",
            "<b>Quick Guide</b><br><br>"
            "<b>Form 3CA</b>: For companies / entities whose accounts are<br>"
            "required to be audited under any other law (e.g. Companies Act 2013).<br><br>"
            "<b>Form 3CB</b>: For persons whose accounts are NOT required to<br>"
            "be audited under any other law — only u/s 44AB of Income Tax Act.<br><br>"
            "<b>Form 3CD</b>: Statement of particulars — companion to 3CA/3CB.<br>"
            "Navigate clause-by-clause using the left panel.<br><br>"
            "<b>Steps:</b><br>"
            "1. Select the appropriate form tab<br>"
            "2. Fill in all mandatory fields (marked *)<br>"
            "3. Click <b>Validate</b> to check for errors<br>"
            "4. Click <b>Generate JSON</b> to export<br>"
            "5. Use <b>Save Draft</b> to save progress and <b>Load Draft</b> to resume<br><br>"
            "<b>PAN Format</b>: AAAAA9999A (5 letters, 4 digits, 1 letter)<br>"
            "<b>Date Format</b>: DD/MM/YYYY")
