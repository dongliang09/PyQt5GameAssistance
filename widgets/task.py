from PyQt5.QtWidgets import (
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QWidget,
    QLineEdit
)
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *


class TaskCard(QFrame):

    def __init__(self, task_data):
        super().__init__()

        self.task_data = task_data
        self.expanded = False

        self.setup_ui()

    def setup_ui(self):

        self.setStyleSheet("""
        QFrame {
            background-color: #1f1f1f;
            border-radius: 14px;
            border: 1px solid #303030;
        }
        """)

        self.main_layout = QVBoxLayout(self)

        # Header
        header_layout = QHBoxLayout()

        self.task_name_label = QLabel(
            self.task_data["name"]
        )

        self.expand_btn = QPushButton("▶")
        self.expand_btn.clicked.connect(
            self.toggle_expand
        )

        header_layout.addWidget(self.task_name_label)
        header_layout.addStretch()
        header_layout.addWidget(self.expand_btn)

        self.main_layout.addLayout(header_layout)

        # Content
        self.content_widget = QWidget()

        content_layout = QVBoxLayout(
            self.content_widget
        )

        self.name_edit = QLineEdit(
            self.task_data["name"]
        )

        content_layout.addWidget(
            QLabel("Task Name")
        )

        content_layout.addWidget(
            self.name_edit
        )

        action_layout = QHBoxLayout()

        save_btn = QPushButton("Save")
        delete_btn = QPushButton("Delete")

        action_layout.addWidget(save_btn)
        action_layout.addWidget(delete_btn)

        content_layout.addLayout(action_layout)

        self.content_widget.hide()

        self.main_layout.addWidget(
            self.content_widget
        )

    def toggle_expand(self):

        self.expanded = not self.expanded

        self.content_widget.setVisible(
            self.expanded
        )

        self.expand_btn.setText(
            "▼" if self.expanded else "▶"
        )


class TaskListWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout(self)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        self.container = QWidget()

        self.task_layout = QVBoxLayout(
            self.container
        )

        scroll.setWidget(self.container)

        layout.addWidget(scroll)

    def load_character(self, character_name):

        self.clear_tasks()

        # Later replace with DB query
        tasks = [
            {"name": "Daily Dungeon"},
            {"name": "Buy Potions"},
            {"name": "Sell Loot"},
            {"name": "AFK Training"}
        ]

        for task in tasks:

            card = TaskCard(task)

            self.task_layout.addWidget(card)

        self.task_layout.addStretch()

    def clear_tasks(self):

        while self.task_layout.count():

            item = self.task_layout.takeAt(0)

            if item.widget():
                item.widget().deleteLater()