"""
Tax Audit Tool - Main Entry Point
Income Tax Portal compliant JSON generator for Forms 3CA, 3CB, 3CD
"""
import sys
import os

# Ensure assets path works for PyInstaller
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

os.environ['TAX_AUDIT_BASE_DIR'] = BASE_DIR

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from ui.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Tax Audit Tool")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("CA Tax Tools")

    # Set application-wide font
    font = QFont("Segoe UI", 9)
    app.setFont(font)

    # Apply stylesheet
    app.setStyleSheet("""
        QMainWindow {
            background-color: #f5f5f5;
        }
        QWidget {
            background-color: #f5f5f5;
            color: #333333;
        }
        QPushButton {
            background-color: #1565C0;
            color: white;
            border: none;
            padding: 6px 16px;
            border-radius: 4px;
            font-weight: bold;
            min-height: 28px;
        }
        QPushButton:hover {
            background-color: #1976D2;
        }
        QPushButton:pressed {
            background-color: #0D47A1;
        }
        QPushButton:disabled {
            background-color: #BDBDBD;
            color: #757575;
        }
        QPushButton#btnDanger {
            background-color: #C62828;
        }
        QPushButton#btnDanger:hover {
            background-color: #D32F2F;
        }
        QPushButton#btnSuccess {
            background-color: #2E7D32;
        }
        QPushButton#btnSuccess:hover {
            background-color: #388E3C;
        }
        QPushButton#btnSecondary {
            background-color: #546E7A;
        }
        QPushButton#btnSecondary:hover {
            background-color: #607D8B;
        }
        QLineEdit, QTextEdit, QComboBox, QDateEdit, QSpinBox, QDoubleSpinBox {
            border: 1px solid #BDBDBD;
            border-radius: 3px;
            padding: 4px 8px;
            background-color: white;
            selection-background-color: #1565C0;
        }
        QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
            border: 2px solid #1565C0;
        }
        QLineEdit[error="true"] {
            border: 2px solid #C62828;
            background-color: #FFEBEE;
        }
        QGroupBox {
            font-weight: bold;
            border: 1px solid #BDBDBD;
            border-radius: 4px;
            margin-top: 8px;
            padding-top: 8px;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
            color: #1565C0;
        }
        QTabWidget::pane {
            border: 1px solid #BDBDBD;
            border-radius: 4px;
        }
        QTabBar::tab {
            background-color: #E3F2FD;
            color: #1565C0;
            padding: 6px 14px;
            margin-right: 2px;
            border-top-left-radius: 4px;
            border-top-right-radius: 4px;
        }
        QTabBar::tab:selected {
            background-color: #1565C0;
            color: white;
        }
        QScrollArea {
            border: none;
        }
        QLabel#sectionHeader {
            font-size: 11pt;
            font-weight: bold;
            color: #1565C0;
            padding: 4px 0;
        }
        QLabel#fieldLabel {
            color: #555555;
        }
        QLabel#mandatory {
            color: #C62828;
        }
        QFrame#separator {
            color: #BDBDBD;
        }
        QStatusBar {
            background-color: #1565C0;
            color: white;
        }
        QMenuBar {
            background-color: #1565C0;
            color: white;
        }
        QMenuBar::item:selected {
            background-color: #1976D2;
        }
        QMenu {
            background-color: white;
            color: #333333;
            border: 1px solid #BDBDBD;
        }
        QMenu::item:selected {
            background-color: #E3F2FD;
            color: #1565C0;
        }
        QCheckBox::indicator:checked {
            background-color: #1565C0;
            border: 1px solid #1565C0;
        }
    """)

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
