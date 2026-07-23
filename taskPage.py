from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

from widgets.character import CharacterSidebar
from widgets.task import TaskCard, TaskListWidget

class TaskPage(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setup_ui()

    def setup_ui(self):

        layout = QHBoxLayout(self)

        self.sidebar = CharacterSidebar()
        self.task_list = TaskListWidget()

        layout.addWidget(self.sidebar)
        layout.addWidget(self.task_list, 1)

        self.sidebar.characterSelected.connect(
            self.task_list.load_character
        )

        self.sidebar.load_characters([
            "Mage001",
            "Knight002",
            "Archer003",
            "Priest004",
            "Mage001",
            "Knight002",
            "Archer003",
            "Priest004",
            "Mage001",
            "Knight002",
            "Archer003",
            "Priest004",
        ])

        self.task_list.load_character(
            "Mage001"
        )

    