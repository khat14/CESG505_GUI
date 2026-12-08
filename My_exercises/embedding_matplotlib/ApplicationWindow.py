from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout
)

from MainWidget import *

class ApplicationWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setCentralWidget(MainWidget(self))
        self.createMenu()

    def createMenu(self):
        pass


