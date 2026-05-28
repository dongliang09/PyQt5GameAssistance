
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtWidgets import *
import qtawesome as qta

from PyQt5.QtGui import QFont


class SettingPage(QWidget):

    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window

        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout(self)

        label = QLabel("游戏设置页（待扩展）")
        label.setFont(QFont("Microsoft YaHei", 24))

        layout.addWidget(label)