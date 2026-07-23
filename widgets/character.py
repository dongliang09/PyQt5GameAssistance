from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QScrollArea,
    QPushButton,
    QLabel
)


class CharacterButton(QPushButton):

    def __init__(self, character_name):
        super().__init__()

        self.character_name = character_name

        self.setCheckable(True)
        self.setFixedSize(90, 100)

        self.setText(character_name)

        self.setStyleSheet("""
        QPushButton {
            background-color: #202020;
            border: 2px solid #303030;
            border-radius: 16px;
            color: white;
            padding: 10px;
        }

        QPushButton:hover {
            border: 2px solid #4d8dff;
        }

        QPushButton:checked {
            background-color: #2f3855;
            border: 2px solid #4d8dff;
        }
        """)


class CharacterSidebar(QWidget):

    characterSelected = pyqtSignal(str)

    def __init__(self):
        super().__init__()

        self.buttons = []

        self.setup_ui()

    def setup_ui(self):

        self.setFixedWidth(120)

        main_layout = QVBoxLayout(self)

        title = QLabel("Characters")
        title.setStyleSheet("""
        color: white;
        font-size: 16px;
        font-weight: bold;
        """)

        main_layout.addWidget(title)

        # Scroll Area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff
        )

        container = QWidget()

        self.character_layout = QVBoxLayout(container)
        self.character_layout.setSpacing(10)

        scroll.setWidget(container)

        main_layout.addWidget(scroll)

    def load_characters(self, character_names):

        self.clear_characters()

        for index, name in enumerate(character_names):

            button = CharacterButton(name)

            button.clicked.connect(
                lambda checked, n=name: self.select_character(n)
            )

            self.character_layout.addWidget(button)

            self.buttons.append(button)

            if index == 0:
                button.setChecked(True)

        self.character_layout.addStretch()

    def select_character(self, character_name):

        clicked_button = self.sender()

        for button in self.buttons:
            button.setChecked(button == clicked_button)

        self.characterSelected.emit(character_name)

    def clear_characters(self):

        while self.character_layout.count():

            item = self.character_layout.takeAt(0)

            if item.widget():
                item.widget().deleteLater()

        self.buttons.clear()