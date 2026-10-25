
import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap, QPainter, QPainterPath
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame,
    QSizePolicy,
)

import os

# print(os.getcwd())
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)


# =========================================================
# MOCK DATA
# =========================================================

ROLES = [
    ("大唐官府一号", "Bard", "F","师门任务", "3", "5","运行中"),
    ("龙宫小号",  "Hunter", "F", "抓宝宝", "3", "10","暂停中"),
    ("普陀山妹妹",  "Shooter", "M", "工会任务", "12", "12","运行中"),
    ("魔王寨大哥",  "Engineer", "F", "跑商", "-", "8","空闲"),
    ("化生寺奶妈",  "Priest", "M", "等待中", "-", "10","空闲"),
    ("狮驼岭大哥",  "Warrior", "M", "副本挂机", "5", "9","运行中"),
    ("方寸山辅助",  "Bard", "F", "种植", "1", "10","运行中"),
]

TASK_CATEGORIES = [
    "日常任务",
    "副本任务",
    "抓宠任务",
    "活动任务",
    "生产采集",
    "经济任务",
    "装备打造",
    "辅助任务",
    "交易任务",
    "其他任务"
]

TASKS = [
    ("副本自动（50-69级）", "适合50-69级副本"),
    ("副本自动（70-89级）", "适合70-89级副本"),
    ("副本自动（90-109级）", "适合90-109级副本"),
    ("副本自动（109-129级）", "适合109-129级副本"),
    ("材料种植", "种植草药与材料"),
    ("金币兑换", "材料兑换游戏币"),
    ("卖材料", "自动出售材料"),
]


# =========================================================
# ROLE CARD
# =========================================================

class RoleRow(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setFixedSize(1200, 250)

        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(16, 14, 16, 14)
        self.layout.setSpacing(16)

        self.cards = []
        self.setRoles(ROLES)

    def clearCards(self):
        while self.layout.count():
            item = self.layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self.cards.clear()

    def setRoles(self, roles):
        self.clearCards()
        for role in roles:
            card = RoleCard()
            card.setData(*role)
            self.cards.append(card)
            self.layout.addWidget(card)
        self.adjustSize()

class RoleCard(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setFixedSize(380, 160)
        self.setObjectName("MainCard")

        self.setStyleSheet("""
            QWidget#MainCard{
                background:white;
                border:1px solid #EAEAEA;
                border-radius:12px;
            }
        """)

        #############################
        # Avatar
        #############################

        self.avatarLabel = QLabel()

        self.statusLabel = QLabel()
        self.statusLabel.setFixedSize(65,24)
        self.statusLabel.setAlignment(Qt.AlignCenter)

        avatarLayout = QVBoxLayout()
        avatarLayout.setAlignment(Qt.AlignCenter)
        avatarLayout.setSpacing(10)

        avatarLayout.addWidget(self.avatarLabel)
        avatarLayout.addWidget(self.statusLabel)

        #############################
        # Text
        #############################

        self.titleLabel = QLabel()
        self.subtitleLabel = QLabel()
        self.progressLabel = QLabel()

        self.titleLabel.setStyleSheet("""
            color:#1A2844;
            font-size:20px;
            font-weight:bold;
        """)

        self.subtitleLabel.setStyleSheet("""
            color:#626D7F;
            font-size:15px;
        """)

        self.progressLabel.setStyleSheet("""
            color:#1A2844;
            font-size:14px;
        """)

        textLayout = QVBoxLayout()
        textLayout.setSpacing(8)
        textLayout.setAlignment(Qt.AlignVCenter)

        textLayout.addWidget(self.titleLabel)
        textLayout.addWidget(self.subtitleLabel)
        textLayout.addWidget(self.progressLabel)

        #############################
        # Main Layout
        #############################

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20,15,20,15)
        layout.setSpacing(20)

        layout.addLayout(avatarLayout)
        layout.addLayout(textLayout)
        layout.addStretch()

    def setData(self, name, occupation, sex, task, progress, total, status,):

        self.titleLabel.setText(name)
        self.subtitleLabel.setText(task)
        self.progressLabel.setText(f"{progress}/{total}")

        if status == "运行中":
            self.statusLabel.setStyleSheet("""
                background:#E8FFF0;
                color:#18A957;
                border:1px solid #A9E7BF;
                border-radius:6px;
            """)

        elif status == "暂停中":
            self.statusLabel.setStyleSheet("""
                background:#FFF5EB;
                color:#FF9233;
                border:1px solid #FFE3CC;
                border-radius:6px;
            """)

        else:
            self.statusLabel.setStyleSheet("""
                background:#F3F4F6;
                color:#666666;
                border:1px solid #DDDDDD;
                border-radius:6px;
            """)

        self.statusLabel.setText(status)

        avatarSize = 70

        imgName = f"{sex}{occupation}.jpeg"
        imgPath = os.path.join(PROJECT_ROOT, "assets", "role", imgName)

        pixmap = QPixmap(imgPath)

        if not pixmap.isNull():

            cropRatio = 0.85
            cropSize = int(min(pixmap.width(), pixmap.height()) * cropRatio)

            x = (pixmap.width() - cropSize) // 2
            y = (pixmap.height() - cropSize) // 2

            cropped = pixmap.copy(x, y, cropSize, cropSize)

            scaled = cropped.scaled(
                avatarSize,
                avatarSize,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )

            self.avatarLabel.setPixmap(self.get_circle_avatar(scaled))
        
    def get_circle_avatar(self, pixmap):
        """Helper function to crop any square image into a perfect circle."""
        size = pixmap.width()
        rounded = QPixmap(size, size)
        rounded.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(rounded)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        path = QPainterPath()
        path.addEllipse(0, 0, size, size)
        painter.setClipPath(path)
        
        painter.drawPixmap(0, 0, pixmap)
        painter.end()
        return rounded