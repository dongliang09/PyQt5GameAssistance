
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtWidgets import *
import qtawesome as qta

from dashboard.roleRow import RoleRow
from fetchHWND import scan_flash_windows


class DashboardPage(QWidget):

    def __init__(self, main_window):
        super().__init__()

        # access MainWindow variables
        self.main_window = main_window

        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Header
        title = QLabel("运行监控")
        title.setObjectName("PageTitle")

        # subtitle = QLabel("实时查看角色运行状态")

        layout.addWidget(title)
        # layout.addWidget(subtitle)

        # Top stats
        # stats_layout = QHBoxLayout()

        # stats_layout.addWidget(self.create_stat_card("▶", "运行中", "3"))
        # stats_layout.addWidget(self.create_stat_card("⏸", "暂停中", "1"))
        # stats_layout.addWidget(self.create_stat_card("⚠", "异常", "0"))
        # stats_layout.addWidget(self.create_stat_card("✔", "已完成", "5"))

        # layout.addLayout(stats_layout)
        self.roleRow = RoleRow(self)

        scrollArea = QScrollArea()
        scrollArea.setWidgetResizable(False)
        scrollArea.setWidget(self.roleRow)

        scrollArea.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scrollArea.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scrollArea.setFrameShape(QFrame.NoFrame)

        layout.addWidget(scrollArea)

        # Middle
        middle_layout = QHBoxLayout()

        # LEFT SIDE
        left_layout = QVBoxLayout()


        # Character Table
        table_card = QFrame()
        table_card.setObjectName("Card")

        # Create and configure the shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)        # Softness
        shadow.setOffset(0, 3)          # Horizontal/Vertical distance
        shadow.setColor(QColor(0, 0, 0, 60)) # Black with transparency

        table_card.setGraphicsEffect(shadow)

        table_layout = QVBoxLayout(table_card)

        top_bar = QHBoxLayout()

        table_title = QLabel("角色运行状态")
        table_title.setObjectName("SectionTitle")

        selectAll_btn = QPushButton("全选")
        selectAll_btn.setObjectName("TableTopBtn")
        toggleView_btn = QPushButton(" 切换")
        toggleView_btn.setObjectName("TableTopBtn")
        toggleView_btn.setIcon(qta.icon('fa5s.th-large'))
        refresh_btn = QPushButton(" 刷新")
        refresh_btn.setObjectName("TableTopBtn")
        refresh_btn.setIcon(qta.icon('fa5s.redo'))

        refresh_btn.clicked.connect(self.refresh_windows)

        # Left side
        top_bar.addWidget(table_title)

        # Push buttons to right side
        top_bar.addStretch()

        top_bar.addWidget(selectAll_btn)
        top_bar.addWidget(toggleView_btn)
        top_bar.addWidget(refresh_btn)

        table_layout.addLayout(top_bar)

        table = QTableWidget(5, 8)

        table.setHorizontalHeaderLabels([
            "",
            "角色名称",
            "当前任务",
            "进度",
            "状态",
            "地图",
            "运行时间",
            "操作"
        ])

        table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        data = [
            ["大唐官府一号", "师门任务", "3/10", "运行中", "长安城", "00:32:11", "⏸ ⛔"],
            ["龙宫小号", "抓宝宝", "2/3", "暂停中", "东海湾", "00:12:55", "▶ ⛔"],
            ["普陀山妹妹", "工会任务", "12/20", "运行中", "傲来国", "01:10:22", "⏸ ⛔"],
            ["魔王寨大哥", "跑商", "1/1", "已完成", "长寿村", "00:44:21", "🔄 📄"],
            ["化生寺奶妈", "等待中", "-", "空闲", "长安城", "00:00:00", "▶ ⛔"],
        ]

        for row, row_data in enumerate(data):
            cb = QCheckBox()
            table.setCellWidget(row, 0, cb)
            for col, value in enumerate(row_data):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignCenter)
                table.setItem(row, col+1, item)

        table_layout.addWidget(table)

        left_layout.addWidget(table_card)

        # Bottom cards
        bottom_layout = QHBoxLayout()

        bottom_layout.addWidget(self.create_quick_add_card(), 1)
        bottom_layout.addWidget(self.create_task_detail_card(), 1)

        left_layout.addLayout(bottom_layout)

        # RIGHT PANEL
        right_card = QFrame()
        right_card.setObjectName("Card")
        right_card.setFixedWidth(330)

        # Create and configure the shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)        # Softness
        shadow.setOffset(0, 3)          # Horizontal/Vertical distance
        shadow.setColor(QColor(0, 0, 0, 60)) # Black with transparency

        right_card.setGraphicsEffect(shadow)

        right_layout = QVBoxLayout(right_card)

        sys_title = QLabel("系统信息")
        sys_title.setObjectName("SectionTitle")

        right_layout.addWidget(sys_title)

        info = QTextEdit()
        info.setReadOnly(True)

        info.setText(
            "🖥 CPU 使用率        23%\n\n"
            "💾 内存占用          1.2 GB\n\n"
            "🪟 窗口数量          5\n\n"
            "🌐 网络状态          正常\n\n"
            "⏰ 启动时间          12:20:05\n\n"
            "━━━━━━━━━━━━━━\n"
            "运行日志\n\n"
            "12:30:01 大唐官府一号 开始师门任务\n"
            "12:30:05 龙宫小号 暂停执行\n"
            "12:30:10 普陀山妹妹 接受工会任务\n"
            "12:30:12 魔王寨大哥 完成跑商\n"
        )

        right_layout.addWidget(info)

        middle_layout.addLayout(left_layout, 3)
        middle_layout.addWidget(right_card, 1)

        layout.addLayout(middle_layout)

    def refresh_windows(self):
        self.main_window.game_accounts = scan_flash_windows()
        print("Updated:", self.main_window.game_accounts)

    # =========================================================
    # QUICK ADD CARD
    # =========================================================

    def create_quick_add_card(self):

        card = QFrame()
        card.setObjectName("Card")

        # Create and configure the shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)        # Softness
        shadow.setOffset(0, 3)          # Horizontal/Vertical distance
        shadow.setColor(QColor(0, 0, 0, 60)) # Black with transparency

        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)

        title = QLabel("快速增加任务")
        title.setObjectName("SectionTitle")

        layout.addWidget(title)

        # TAB MODE
        tabs = QTabWidget()

        # =====================================================
        # SINGLE ROLE
        # =====================================================

        single_tab = QWidget()
        single_layout = QFormLayout(single_tab)

        role_box = QComboBox()
        role_box.addItems([
            "大唐官府一号",
            "龙宫小号",
            "普陀山妹妹"
        ])

        task_box = QComboBox()
        task_box.addItems([
            "师门任务",
            "抓宝宝",
            "工会任务",
            "跑商"
        ])

        count_box = QSpinBox()
        count_box.setValue(10)

        single_layout.addRow("角色:", role_box)
        single_layout.addRow("任务类型:", task_box)
        single_layout.addRow("任务次数:", count_box)

        single_btn = QPushButton("➕ 添加到当前角色")
        single_btn.setObjectName("BlueButton")

        single_layout.addRow(single_btn)

        # =====================================================
        # ALL ROLE
        # =====================================================

        all_tab = QWidget()

        all_layout = QVBoxLayout(all_tab)

        desc = QLabel(
            "为所有角色同时添加相同任务（将添加到任务队列尾部）"
        )

        all_layout.addWidget(desc)

        form = QFormLayout()

        all_task = QComboBox()
        all_task.addItems([
            "师门任务",
            "抓宝宝",
            "工会任务",
            "跑商"
        ])

        all_count = QSpinBox()
        all_count.setValue(10)

        priority = QComboBox()
        priority.addItems([
            "高",
            "中",
            "低"
        ])

        form.addRow("任务类型:", all_task)
        form.addRow("任务次数:", all_count)
        form.addRow("优先级:", priority)

        all_layout.addLayout(form)

        # OPTIONS
        option1 = QCheckBox(
            "跳过当前任务，立即执行新任务"
        )

        option2 = QCheckBox(
            "使用默认参数"
        )

        option2.setChecked(True)

        all_layout.addWidget(option1)
        all_layout.addWidget(option2)

        add_all_btn = QPushButton("➕ 为所有角色添加任务")
        add_all_btn.setObjectName("BlueButton")

        all_layout.addSpacing(10)
        all_layout.addWidget(add_all_btn)

        tabs.addTab(single_tab, "单角色添加")
        tabs.addTab(all_tab, "所有角色同时添加")

        layout.addWidget(tabs)

        return card

     # =========================================================
    # TASK DETAIL CARD
    # =========================================================

    def create_task_detail_card(self):

        card = QFrame()
        card.setObjectName("Card")

        # Create and configure the shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)        # Softness
        shadow.setOffset(0, 3)          # Horizontal/Vertical distance
        shadow.setColor(QColor(0, 0, 0, 60)) # Black with transparency

        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)

        title = QLabel("当前任务详情")
        title.setObjectName("SectionTitle")

        layout.addWidget(title)

        detail = QTextEdit()
        detail.setReadOnly(True)

        detail.setText(
            "角色: 大唐官府一号\n\n"
            "任务类型: 师门任务\n\n"
            "当前进度: 第 3 / 10 轮\n\n"
            "当前目标: 程咬金\n\n"
            "开始时间: 12:28:00\n\n"
            "预计完成: 12:53:30\n\n"
            "状态: 执行中"
        )

        layout.addWidget(detail)

        return card

    # =========================================================
    # STAT CARD
    # =========================================================

    def create_stat_card(self, icon, title, value):

        ## for the top stats on dashboard page, currently not used, can be extended in the future

        card = QFrame()
        card.setObjectName("Card")
        card.setMinimumHeight(110)

        layout = QVBoxLayout(card)

        top = QLabel(f"{icon}  {title}")
        top.setFont(QFont("Microsoft YaHei", 12))

        num = QLabel(value)
        num.setFont(QFont("Microsoft YaHei", 28, QFont.Bold))

        layout.addWidget(top)
        layout.addWidget(num)

        return card