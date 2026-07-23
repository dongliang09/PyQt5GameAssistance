import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtWidgets import *
import qtawesome as qta

from dashboard.dashboard import DashboardPage
from taskPage import TaskPage
from settingPage import SettingPage

# =========================================================
# MAIN WINDOW
# =========================================================

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        with open("style.qss", "r", encoding="utf-8") as f:
            self.setStyleSheet(f.read())

        self.game_accounts = [] #store account info
        self.game_accounts_dict = {}

        self.setWindowTitle("魔力学堂脚本助手")
        self.resize(1600, 950)

        root = QWidget()
        self.setCentralWidget(root)

        main_layout = QHBoxLayout(root)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Sidebar
        sidebar = self.create_sidebar()
        main_layout.addWidget(sidebar)

        # Pages
        self.pages = QStackedWidget()

        self.dashboard_page = DashboardPage(self)
        self.taskPage = TaskPage(self)
        self.settingPage = SettingPage(self)

        self.pages.addWidget(self.dashboard_page)
        self.pages.addWidget(self.taskPage)
        self.pages.addWidget(self.settingPage)

        main_layout.addWidget(self.pages)

    # =========================================================
    # SIDEBAR
    # =========================================================

    def create_sidebar(self):

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(260)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        title = QLabel("🐵 梦幻西游脚本助手")
        title.setFont(QFont("Microsoft YaHei", 15, QFont.Bold))

        layout.addWidget(title)
        layout.addSpacing(25)

        self.btn_dashboard = QPushButton(" 运行监控")
        self.btn_dashboard.setIcon(qta.icon('fa5s.home'))
        self.btn_task = QPushButton(" 任务管理")
        self.btn_task.setIcon(qta.icon('fa5s.edit'))
        self.btn_setting = QPushButton(" 游戏设置")
        self.btn_setting.setIcon(qta.icon('fa5s.cog'))

        buttons = [
            self.btn_dashboard,
            self.btn_task,
            self.btn_setting
        ]

        for btn in buttons:
            btn.setObjectName("MenuButton")
            btn.setCheckable(True)
            layout.addWidget(btn)

        self.btn_dashboard.setChecked(True)

        self.btn_dashboard.clicked.connect(lambda: self.switch_page(0))
        self.btn_task.clicked.connect(lambda: self.switch_page(1))
        self.btn_setting.clicked.connect(lambda: self.switch_page(2))

        layout.addStretch()

        start_btn = QPushButton(" 全部开始")
        start_btn.setIcon(qta.icon('fa5s.play', color='#22aa55'))
        start_btn.setObjectName("GreenButton")

        pause_btn = QPushButton(" 全部暂停")
        pause_btn.setIcon(qta.icon('fa5s.pause', color='#ff9800'))
        pause_btn.setObjectName("OrangeButton")

        stop_btn = QPushButton(" 全部停止")
        stop_btn.setIcon(qta.icon('fa5s.ban', color='#ff4d4f'))
        stop_btn.setObjectName("RedButton")


        layout.addWidget(start_btn)
        layout.addWidget(pause_btn)
        layout.addWidget(stop_btn)
        layout.addSpacing(10)

        return sidebar

    def switch_page(self, index):

        self.pages.setCurrentIndex(index)

        self.btn_dashboard.setChecked(index == 0)
        self.btn_task.setChecked(index == 1)
        self.btn_setting.setChecked(index == 2)




# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    app = QApplication(sys.argv)
    # app.setFont(QFont("Noto Sans SC", 10))
    app.setFont(QFont("Microsoft YaHei", 10))
    

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())