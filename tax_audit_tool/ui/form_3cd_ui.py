"""
Form 3CD UI — Clause-based navigation with all 44 clauses
"""
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QListWidget,
                              QListWidgetItem, QScrollArea, QLabel, QStackedWidget,
                              QSplitter, QGridLayout, QPushButton, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from ui.form_base import FormBase
from ui.widgets import FieldWidget, InfoBanner, SectionPanel
from json_builder.schema_3cd import CLAUSES, validate_3cd, build_3cd_json


class Form3CDPage(FormBase):
    FORM_TYPE = "3CD"

    def _build_form(self):
        # Override default layout with clause navigator
        self._field_widgets = {}
        self._clause_pages = {}
        self._clause_list_items = {}

        # Build a top label
        lbl = QLabel("Form 3CD – Statement of Particulars (Clauses 1–44)")
        lbl.setObjectName("sectionHeader")
        lbl.setStyleSheet("font-size: 12pt; font-weight: bold; color: #1565C0; padding: 4px 0;")
        self.form_layout.addWidget(lbl)

        # Splitter: clause list + clause content
        splitter = QSplitter(Qt.Horizontal)
        splitter.setChildrenCollapsible(False)

        # Left: clause navigation list
        nav_widget = QWidget()
        nav_layout = QVBoxLayout(nav_widget)
        nav_layout.setContentsMargins(0, 0, 0, 0)

        nav_label = QLabel("Clauses")
        nav_label.setStyleSheet("font-weight: bold; color: #1565C0; padding: 4px;")
        nav_layout.addWidget(nav_label)

        self.clause_list = QListWidget()
        self.clause_list.setStyleSheet("""
            QListWidget {
                border: 1px solid #BDBDBD;
                background-color: #FAFAFA;
            }
            QListWidget::item {
                padding: 6px 8px;
                border-bottom: 1px solid #EEEEEE;
            }
            QListWidget::item:selected {
                background-color: #1565C0;
                color: white;
            }
            QListWidget::item:hover {
                background-color: #E3F2FD;
            }
        """)
        self.clause_list.setFixedWidth(200)
        nav_layout.addWidget(self.clause_list)
        splitter.addWidget(nav_widget)

        # Right: stacked clause pages
        self.clause_stack = QStackedWidget()
        splitter.addWidget(self.clause_stack)
        splitter.setSizes([200, 600])

        # Populate clauses
        current_part = None
        for i, clause_def in enumerate(CLAUSES):
            part = clause_def.get("part", "")
            if part != current_part:
                current_part = part
                part_item = QListWidgetItem(f"── {part} ──")
                part_item.setFlags(Qt.ItemIsEnabled)  # not selectable
                part_item.setForeground(Qt.darkGray)
                font = part_item.font()
                font.setBold(True)
                part_item.setFont(font)
                self.clause_list.addItem(part_item)

            clause_key = str(clause_def["clause"])
            item_text = f"Cl. {clause_key}: {clause_def['label'].split(':')[1].strip()[:30]}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, clause_key)
            self.clause_list.addItem(item)
            self._clause_list_items[clause_key] = item

            # Build clause page
            page = self._build_clause_page(clause_def)
            self.clause_stack.addWidget(page)
            self._clause_pages[clause_key] = (page, self.clause_stack.count() - 1)

        self.clause_list.currentItemChanged.connect(self._on_clause_selected)
        # Select first selectable item
        for i in range(self.clause_list.count()):
            item = self.clause_list.item(i)
            if item.flags() & Qt.ItemIsSelectable:
                self.clause_list.setCurrentItem(item)
                break

        self.form_layout.addWidget(splitter, 1)

    def _build_clause_page(self, clause_def: dict) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        header = QLabel(clause_def["label"])
        header.setStyleSheet("font-size: 11pt; font-weight: bold; color: #1565C0; padding: 4px 0;")
        header.setWordWrap(True)
        layout.addWidget(header)

        frame = QFrame()
        frame.setFrameShape(QFrame.HLine)
        frame.setStyleSheet("color: #BDBDBD;")
        layout.addWidget(frame)

        # Scroll within clause page
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        fields_widget = QWidget()
        grid = QGridLayout(fields_widget)
        grid.setVerticalSpacing(8)
        grid.setHorizontalSpacing(12)
        grid.setColumnStretch(0, 1)

        clause_key = str(clause_def["clause"])
        for row_idx, field_def in enumerate(clause_def.get("fields", [])):
            storage_key = f"clause_{clause_key}.{field_def['key']}"
            fw = FieldWidget(field_def)
            self._field_widgets[storage_key] = fw
            grid.addWidget(fw, row_idx, 0, 1, 2)

        # Fill remaining space
        grid.setRowStretch(len(clause_def.get("fields", [])), 1)

        scroll.setWidget(fields_widget)
        layout.addWidget(scroll, 1)

        # Navigation buttons
        nav_bar = QHBoxLayout()
        btn_prev = QPushButton("◀  Previous Clause")
        btn_prev.setObjectName("btnSecondary")
        btn_prev.clicked.connect(lambda: self._navigate(-1))
        nav_bar.addWidget(btn_prev)

        nav_bar.addStretch()

        btn_next = QPushButton("Next Clause  ▶")
        btn_next.setObjectName("btnSecondary")
        btn_next.clicked.connect(lambda: self._navigate(1))
        nav_bar.addWidget(btn_next)

        layout.addLayout(nav_bar)
        return page

    def _on_clause_selected(self, current, previous):
        if not current:
            return
        clause_key = current.data(Qt.UserRole)
        if clause_key and clause_key in self._clause_pages:
            _, stack_idx = self._clause_pages[clause_key]
            self.clause_stack.setCurrentIndex(stack_idx)

    def _navigate(self, direction: int):
        """Navigate to previous or next selectable clause."""
        current = self.clause_list.currentRow()
        total = self.clause_list.count()
        idx = current + direction
        while 0 <= idx < total:
            item = self.clause_list.item(idx)
            if item and (item.flags() & Qt.ItemIsSelectable):
                self.clause_list.setCurrentItem(item)
                return
            idx += direction

    def validate_form(self) -> list:
        data = self.get_form_data()
        return validate_3cd(data)

    def build_json(self, data: dict) -> dict:
        return build_3cd_json(data)
