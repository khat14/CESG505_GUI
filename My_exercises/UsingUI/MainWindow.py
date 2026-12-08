# This Python file uses the following encoding: utf-8
from pathlib import Path
from PyQt6.QtWidgets import QMainWindow, QHBoxLayout
from PyQt6 import uic
from Plotter import *


class MainWindow(QMainWindow):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.load_ui()
        self.createConnections()
        self.textBrowser.setText("What a quarter!")
        self.show()

    def load_ui(self):
        path = Path(__file__).resolve().parent / "MainWindow.ui"
        uic.loadUi(path,self)
        self.plotter = Plotter()
        lyt = QHBoxLayout(self.plotContainer)
        lyt.addWidget(self.plotter)

    def createConnections(self):
        self.exit_btn.clicked.connect(self.on_exit_btn_clicked)
        self.redraw_btn.clicked.connect(self.on_redraw_btn_clicked)

    def on_exit_btn_clicked(self):
        self.close()

    def on_redraw_btn_clicked(self):
        if self.showStreetNames.isChecked():
            msg = "Street names shall be shown"
        else:
            msg = "Don't show street names"
        self.textBrowser.setText(msg)
