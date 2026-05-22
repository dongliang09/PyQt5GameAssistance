# pip install PyQt5 qfluentwidgets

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
    QTableWidgetItem,
    QHeaderView,
)

from qfluentwidgets import (
    FluentWindow,
    SubtitleLabel,
    BodyLabel,
    PushButton,
    PrimaryPushButton,
    StrongBodyLabel,
    TableWidget,
    CardWidget,
    ProgressBar,
    InfoBadge,
    InfoBadgePosition,
    FluentIcon as FIF,
    NavigationItemPosition,
    ComboBox,
    SpinBox,
    CheckBox,
    LineEdit,
    setTheme,
    Theme,
    ScrollArea,
    Pivot,
)


# =========================================================
# CHARACTER CARD
# =========================================================

class CharacterCard(CardWidget):

    def __init__(
        self,
        role_name,
        task_name,
        progress,
        location,
        status,
        runtime,
        parent=None
    ):
        super().__init__(parent)

        self.setFixedHeight(130)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        # LEFT
        left_layout = QVBoxLayout()

        name = StrongBodyLabel(role_name)
        task = BodyLabel(f"当前任务：{task_name}")
        location_label = BodyLabel(f"地图：{location}")
        runtime_label = BodyLabel(f"运行时间：{runtime}")

        left_layout.addWidget(name)
        left_layout.addWidget(task)
        left_layout.addWidget(location_label)
        left_layout.addWidget(runtime_label)

        # CENTER
        center_layout = QVBoxLayout()

        progress_label = BodyLabel(f"任务进度：{progress}")

        progress_bar = ProgressBar()
        progress_bar.setValue(int(progress.split("/")[0]) * 10)

        center_layout.addWidget(progress_label)
        center_layout.addWidget(progress_bar)

        # RIGHT
        right_layout = QVBoxLayout()

        if status == "运行中":
            badge = InfoBadge.success("运行中")
        elif status == "暂停":
            badge = InfoBadge.warning("暂停")
        else:
            badge = InfoBadge.error("异常")

        pause_btn = PushButton("暂停")
        stop_btn = PushButton("停止")

        right_layout.addWidget(badge)
        right_layout.addSpacing(10)
        right_layout.addWidget(pause_btn)
        right_layout.addWidget(stop_btn)

        layout.addLayout(left_layout, 3)
        layout.addLayout(center_layout, 2)
        layout.addLayout(right_layout, 1)


# =========================================================
# QUICK ADD PANEL
# =========================================================

class QuickAddPanel(CardWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(20)

        title = SubtitleLabel("快速增加任务")

        layout.addWidget(title)

        # mode switch
        pivot = Pivot()

        pivot.addItem(
            routeKey="single",
            text="单角色添加"
        )

        pivot.addItem(
            routeKey="all",
            text="所有角色同时添加"
        )

        layout.addWidget(pivot)

        # FORM
        form_layout = QVBoxLayout()

        task_box = ComboBox()
        task_box.addItems([
            "师门任务",
            "抓宝宝",
            "工会任务",
            "跑商"
        ])

        count_box = SpinBox()
        count_box.setValue(10)

        priority_box = ComboBox()
        priority_box.addItems([
            "高",
            "中",
            "低"
        ])

        form_layout.addWidget(BodyLabel("任务类型"))
        form_layout.addWidget(task_box)

        form_layout.addWidget(BodyLabel("任务次数"))
        form_layout.addWidget(count_box)

        form_layout.addWidget(BodyLabel("优先级"))
        form_layout.addWidget(priority_box)

        # OPTIONS
        force_check = CheckBox("跳过当前任务立即执行")
        default_check = CheckBox("使用默认参数")
        default_check.setChecked(True)

        form_layout.addWidget(force_check)
        form_layout.addWidget(default_check)

        add_btn = PrimaryPushButton("为所有角色添加任务")
        add_btn.setIcon(FIF.ADD)

        form_layout.addSpacing(10)
        form_layout.addWidget(add_btn)

        layout.addLayout(form_layout)


# =========================================================
# DASHBOARD PAGE
# =========================================================

class DashboardPage(QWidget):

    def __init__(self):
        super().__init__()

        root = QVBoxLayout(self)
        root.setContentsMargins(30, 30, 30, 30)
        root.setSpacing(20)

        # TITLE
        title = QLabel("运行监控")
        title.setFont(QFont("Segoe UI", 28, QFont.Bold))

        subtitle = BodyLabel("实时查看角色运行状态")

        root.addWidget(title)
        root.addWidget(subtitle)

        # TOP STATS
        stats_layout = QHBoxLayout()

        stats_layout.addWidget(
            self.create_stat_card("运行中", "3", FIF.PLAY)
        )

        stats_layout.addWidget(
            self.create_stat_card("暂停中", "1", FIF.PAUSE)
        )

        stats_layout.addWidget(
            self.create_stat_card("异常", "0", FIF.CLOSE)
        )

        stats_layout.addWidget(
            self.create_stat_card("已完成", "5", FIF.ACCEPT)
        )

        root.addLayout(stats_layout)

        # MAIN AREA
        main_layout = QHBoxLayout()

        # LEFT
        left_layout = QVBoxLayout()

        char1 = CharacterCard(
            "大唐官府一号",
            "师门任务",
            "3/10",
            "长安城",
            "运行中",
            "00:32:11"
        )

        char2 = CharacterCard(
            "龙宫小号",
            "抓宝宝",
            "2/3",
            "东海湾",
            "暂停",
            "00:12:55"
        )

        char3 = CharacterCard(
            "普陀山妹妹",
            "工会任务",
            "12/20",
            "傲来国",
            "运行中",
            "01:10:22"
        )

        left_layout.addWidget(char1)
        left_layout.addWidget(char2)
        left_layout.addWidget(char3)

        quick_add = QuickAddPanel()

        left_layout.addWidget(quick_add)

        # RIGHT
        right_card = CardWidget()
        right_card.setFixedWidth(340)

        right_layout = QVBoxLayout(right_card)
        right_layout.setContentsMargins(24, 24, 24, 24)

        sys_title = SubtitleLabel("系统信息")

        cpu = BodyLabel("CPU 使用率：23%")
        mem = BodyLabel("内存占用：1.2GB")
        window = BodyLabel("窗口数量：5")
        network = BodyLabel("网络状态：正常")

        right_layout.addWidget(sys_title)
        right_layout.addSpacing(10)
        right_layout.addWidget(cpu)
        right_layout.addWidget(mem)
        right_layout.addWidget(window)
        right_layout.addWidget(network)

        right_layout.addSpacing(20)

        log_title = SubtitleLabel("运行日志")

        logs = [
            "12:30 开始师门任务",
            "12:31 自动补给",
            "12:32 遇到宝宝",
            "12:33 完成任务",
        ]

        right_layout.addWidget(log_title)

        for log in logs:
            right_layout.addWidget(BodyLabel(log))

        right_layout.addStretch()

        main_layout.addLayout(left_layout, 3)
        main_layout.addWidget(right_card, 1)

        root.addLayout(main_layout)

    def create_stat_card(self, title, value, icon):

        card = CardWidget()
        card.setFixedHeight(110)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 16, 20, 16)

        top_layout = QHBoxLayout()

        icon_label = QLabel()
        icon_label.setPixmap(icon.icon().pixmap(24, 24))

        top_layout.addWidget(icon_label)
        top_layout.addWidget(BodyLabel(title))
        top_layout.addStretch()

        number = QLabel(value)
        number.setFont(QFont("Segoe UI", 28, QFont.Bold))

        layout.addLayout(top_layout)
        layout.addWidget(number)

        return card


# =========================================================
# MAIN WINDOW
# =========================================================

class Window(FluentWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("梦幻西游脚本助手")
        self.resize(1650, 980)

        self.dashboard = DashboardPage()
        self.dashboard.setObjectName("dashboard")

        self.addSubInterface(
            self.dashboard,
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

    sys.exit(app.exec_())