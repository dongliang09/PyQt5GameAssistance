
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

        # self.setFixedSize(230, 110)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)

        # Add role cards
        for (name, occupation, sex, task, progress, total, status) in ROLES:
            card = RoleCard(name, occupation, sex, task, progress, total, status)
            layout.addWidget(card)

class RoleCard(QWidget):

    def __init__(self, name, occupation, sex, task, progress, total, status, parent=None):
        super().__init__(parent)
        self.name = name
        self.ocupation = occupation
        self.sex = sex
        self.task = task
        self.progress = progress
        self.total = total
        self.status = status
        self.initUI()
        
    def initUI(self):
        # 1. Main Widget Container Styling
        self.setFixedSize(380, 160)
        self.setObjectName("MainCard")
        self.setStyleSheet("""
            QWidget#MainCard {
                background-color: #FFFFFF;
                border: 1px solid #EAEAEA;
                border-radius: 12px;
            }
        """)
        
        # 2. Left Side: Avatar & Status Label
        avatar_layout = QVBoxLayout()
        avatar_layout.setSpacing(10)
        avatar_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Avatar (Circular Image)
        self.avatar_label = QLabel()
        avatar_size = 70
        # Replace 'avatar.png' with your actual image path
        img_name = f"{self.sex}{self.ocupation}.jpeg"  # Assuming the image name is based on occupation
        img_path = os.path.join(PROJECT_ROOT, "assets", "role", img_name)
        pixmap = QPixmap(img_path)
        # Crop to the center 85%
        crop_ratio = 0.85
        crop_size = int(min(pixmap.width(), pixmap.height()) * crop_ratio)
        x = (pixmap.width() - crop_size) // 2
        y = (pixmap.height() - crop_size) // 2
        cropped = pixmap.copy(x, y, crop_size, crop_size)
        # Scale to avatar size
        scaled = cropped.scaled(avatar_size, avatar_size, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.avatar_label.setPixmap(self.get_circle_avatar(scaled))
        
        # Status Badge (暂停中 / Paused)
        status_label = QLabel(self.status)
        status_label.setFixedSize(65, 24)
        status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        status_label.setStyleSheet("""
            background-color: #FFF5EB;
            color: #FF9233;
            border: 1px solid #FFE3CC;
            border-radius: 6px;
            font-size: 12px;
            font-family: "Microsoft YaHei", sans-serif;
        """)
        
        avatar_layout.addWidget(self.avatar_label)
        avatar_layout.addWidget(status_label)
        
        # 3. Right Side: Text Information
        text_layout = QVBoxLayout()
        text_layout.setSpacing(8)
        text_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        
        # Username Title
        title_label = QLabel(self.name)
        title_label.setStyleSheet("""
            color: #1A2844;
            font-size: 20px;
            font-weight: bold;
            font-family: "Microsoft YaHei", sans-serif;
        """)
        
        # Subtitle Activity
        subtitle_label = QLabel(self.task)
        subtitle_label.setStyleSheet("""
            color: #626D7F;
            font-size: 15px;
            font-family: "Microsoft YaHei", sans-serif;
        """)
        
        # Progress Information
        progress_label = QLabel(f"{self.progress}/{self.total}")
        progress_label.setStyleSheet("""
            color: #1A2844;
            font-size: 14px;
            font-family: "Microsoft YaHei", sans-serif;
        """)
        
        text_layout.addWidget(title_label)
        text_layout.addWidget(subtitle_label)
        
        # 4. Assemble Main Layout
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(20, 15, 20, 15)
        main_layout.setSpacing(20)
        
        main_layout.addLayout(avatar_layout)
        main_layout.addLayout(text_layout)
        main_layout.addStretch() # Pushes layout to the left

        self.setLayout(main_layout)
        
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