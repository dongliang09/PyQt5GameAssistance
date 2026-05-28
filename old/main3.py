# pip install PyQt5 qfluentwidgets
# 运行: python main.py

import sys
print(sys.executable)
print(sys.version)

import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame,
    QSizePolicy,
)

from qfluentwidgets import (
    FluentWindow,
    ScrollArea,
    CardWidget,
    PushButton,
    PrimaryPushButton,
    BodyLabel,
    SubtitleLabel,
    StrongBodyLabel,
    ComboBox,
    SpinBox,
    SegmentedWidget,
    FluentIcon as FIF,
    NavigationItemPosition,
    setTheme,
    Theme,
    InfoBadge,
)


# =========================================================
# MOCK DATA
# =========================================================

ROLES = [
    ("大唐官府一号", "师门任务", "第3/10环", "运行中"),
    ("龙宫小号", "抓宝宝", "第2/3轮", "暂停中"),
    ("普陀山妹妹", "工会任务", "第12/20环", "运行中"),
    ("魔王寨大哥", "跑商", "已完成", "空闲"),
    ("化生寺奶妈", "等待中", "-", "空闲"),
    ("狮驼岭大哥", "副本挂机", "第5/10轮", "运行中"),
    ("方寸山辅助", "种植", "第1/6轮", "运行中"),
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

class RoleCard(CardWidget):

    def __init__(self, name, task, progress, status):
        super().__init__()

        self.setFixedSize(230, 110)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)

        title = StrongBodyLabel(name)
        layout.addWidget(title)

        layout.addWidget(BodyLabel(task))
        layout.addWidget(BodyLabel(progress))

        if status == "运行中":
            badge = InfoBadge.success("运行中")
        elif status == "暂停中":
            badge = InfoBadge.warning("暂停中")
        else:
            badge = InfoBadge.info("空闲")

        layout.addWidget(badge)


# =========================================================
# TASK CATEGORY CARD
# =========================================================

class CategoryCard(CardWidget):

    def __init__(self, title):
        super().__init__()

        self.setFixedHeight(70)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)

        label = StrongBodyLabel(title)
        layout.addWidget(label)

        desc = BodyLabel("点击查看任务")
        layout.addWidget(desc)


# =========================================================
# TASK ITEM CARD
# =========================================================

class TaskItemCard(CardWidget):

    def __init__(self, title, desc):
        super().__init__()

        self.setFixedHeight(95)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)

        left = QVBoxLayout()
        left.addWidget(StrongBodyLabel(title))
        left.addWidget(BodyLabel(desc))

        add_btn = PushButton("添加")
        add_btn.setIcon(FIF.ADD)

        layout.addLayout(left)
        layout.addStretch()
        layout.addWidget(add_btn)


# =========================================================
# PREVIEW PANEL
# =========================================================

class PreviewPanel(CardWidget):

    def __init__(self):
        super().__init__()

        self.setFixedWidth(320)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        layout.addWidget(SubtitleLabel("待添加任务预览"))

        layout.addWidget(StrongBodyLabel("副本自动（70-89级）"))
        layout.addWidget(BodyLabel("副本等级：70-89级"))
        layout.addWidget(BodyLabel("副本难度：普通"))
        layout.addWidget(BodyLabel("预计耗时：45-60分钟"))

        layout.addSpacing(10)
        layout.addWidget(SubtitleLabel("添加设置"))

        count = SpinBox()
        count.setValue(1)

        priority = ComboBox()
        priority.addItems(["低", "中", "高"])

        layout.addWidget(BodyLabel("任务次数"))
        layout.addWidget(count)

        layout.addWidget(BodyLabel("优先级"))
        layout.addWidget(priority)

        add_btn = PrimaryPushButton("添加到队列")
        add_btn.setIcon(FIF.ADD)

        layout.addStretch()
        layout.addWidget(add_btn)


# =========================================================
# QUICK ADD PAGE
# =========================================================

class QuickAddPage(QWidget):

    def __init__(self):
        super().__init__()

        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(18)

        # top tabs
        tabs = SegmentedWidget()
        tabs.addItem(
            routeKey="quick",
            text="快速添加任务",
            onClick=lambda: None
        )
        tabs.addItem(
            routeKey="detail",
            text="任务详情与修改",
            onClick=lambda: None
        )
        tabs.addItem(
            routeKey="setting",
            text="游戏个性化设置",
            onClick=lambda: None
        )
        tabs.setCurrentItem("quick")

        root.addWidget(tabs)

        # =====================================================
        # ROLES
        # =====================================================

        root.addWidget(SubtitleLabel("选择角色"))

        role_scroll = ScrollArea()
        role_scroll.setWidgetResizable(True)
        role_scroll.setFixedHeight(150)

        role_container = QWidget()
        role_layout = QHBoxLayout(role_container)
        role_layout.setContentsMargins(0, 0, 0, 0)
        role_layout.setSpacing(12)

        for role in ROLES:
            role_layout.addWidget(RoleCard(*role))

        role_layout.addStretch()

        role_scroll.setWidget(role_container)
        root.addWidget(role_scroll)

        # =====================================================
        # MAIN 3 COLUMNS
        # =====================================================

        main_layout = QHBoxLayout()
        main_layout.setSpacing(16)

        # LEFT category scroll
        category_scroll = ScrollArea()
        category_scroll.setWidgetResizable(True)
        category_scroll.setMinimumWidth(280)

        category_container = QWidget()
        category_layout = QVBoxLayout(category_container)
        category_layout.setSpacing(10)

        category_layout.addWidget(SubtitleLabel("任务分类"))

        for cat in TASK_CATEGORIES:
            category_layout.addWidget(CategoryCard(cat))

        category_layout.addStretch()

        category_scroll.setWidget(category_container)

        # CENTER tasks scroll
        task_scroll = ScrollArea()
        task_scroll.setWidgetResizable(True)

        task_container = QWidget()
        task_layout = QVBoxLayout(task_container)
        task_layout.setSpacing(12)

        task_layout.addWidget(SubtitleLabel("任务类型与选项"))

        for task in TASKS:
            task_layout.addWidget(TaskItemCard(*task))

        task_layout.addStretch()

        task_scroll.setWidget(task_container)

        # RIGHT preview
        preview = PreviewPanel()

        main_layout.addWidget(category_scroll, 1)
        main_layout.addWidget(task_scroll, 2)
        main_layout.addWidget(preview, 1)

        root.addLayout(main_layout)


# =========================================================
# WINDOW
# =========================================================

class Window(FluentWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("梦幻西游脚本助手")
        self.resize(1650, 980)

        self.quick_page = QuickAddPage()
        self.quick_page.setObjectName("quickAddPage")

        self.addSubInterface(
            self.quick_page,
            FIF.HOME,
            "运行监控",
            NavigationItemPosition.TOP
        )

        self.show()


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":
    app = QApplication(sys.argv)

    setTheme(Theme.LIGHT)

    w = Window()
    w.show()

    sys.exit(app.exec())