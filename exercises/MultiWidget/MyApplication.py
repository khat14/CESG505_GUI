from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import QMainWindow, QWidget, QCheckBox, QTextBrowser, QVBoxLayout
from MyFancyPanel import MyFancyPanel


class MyApplication(QMainWindow):
    def __init__(self, parent=None):
        super(MyApplication, self).__init__(parent)
        self.initUI()
        self.setConnections()

    def initUI(self):
        # self.setCentralWidget(MyFancyPanel(self))
        w = QWidget()
        self.fancyPanel = MyFancyPanel()
        self.browser    = QTextBrowser()

        lyt = QVBoxLayout(w)
        lyt.setContentsMargins(0,0,0,0)
        lyt.setSpacing(0)
        lyt.addWidget(self.fancyPanel)
        lyt.addWidget(self.browser)

        self.setCentralWidget(w)

        self.browser.hide()
        self.statusBar().showMessage("Ready")

        # add a menu
        tools = self.menuBar().addMenu("Tools")

        info = QAction("&Info", self)
        info.triggered.connect(self.on_info)
        tools.addAction(info)

        noinfo = QAction("&NoInfo", self)
        noinfo.triggered.connect(self.on_noinfo)
        tools.addAction(noinfo)


    def setConnections(self):
        self.fancyPanel.newmessage.connect(self.on_new_message)

    def on_panel2_clicked(self):
        self.statusBar().showMessage("Panel 2 clicked")

    def on_new_message(self, txt):
        self.statusBar().showMessage(txt)

    def on_info(self):
        # print('info selected')
        self.browser.show()

    def on_noinfo(self):
        self.browser.hide()