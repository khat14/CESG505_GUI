from PyQt6.QtWidgets import QFrame, QLabel, QCheckBox, QVBoxLayout
from PyQt6.QtCore import pyqtSignal

class MyPanel(QFrame):

    stateChanged = pyqtSignal()

    def __init__(self, name='Panel 0', parent=None):
        super(MyPanel, self).__init__(parent)
        self.initUI()
        self.setName(name)
        self.createConnections()

    def initUI(self):
        self.lbl = QLabel()
        self._chkbox = QCheckBox("Check this!")

        lyt = QVBoxLayout(self)
        lyt.addWidget(self.lbl)
        lyt.addWidget(self._chkbox)

        self.setFrameShape(QFrame.Shape.StyledPanel)

    def createConnections(self):
        self._chkbox.clicked.connect(self.on_clicked)

    def on_clicked(self):
        name = self.lbl.text()
        if self._chkbox.isChecked():
            print(f'{name} is checked')
        else:
            print(f'{name} is not checked')

        self.stateChanged.emit()

    def setChecked(self, state):
        self._chkbox.setChecked(state)

    def isChecked(self):
        return self._chkbox.isChecked()

    def setName(self, name):
        self.lbl.setText(name)

