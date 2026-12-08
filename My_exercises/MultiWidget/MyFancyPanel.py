from PyQt6.QtWidgets import QWidget, QGridLayout
from PyQt6.QtCore import pyqtSignal

from MyPanel import *

class MyFancyPanel(QWidget):

    newmessage = pyqtSignal(str)

    def __init__(self, parent=None):
        super(MyFancyPanel, self).__init__(parent)
        self.initUI()
        self.createConnections()

    def initUI(self):
        self.panel1 = MyPanel("Panel 1")
        self.panel2 = MyPanel("Panel 2")
        self.panel3 = MyPanel("Panel 3")
        self.panel4 = MyPanel("Panel 4")
        self.panel5 = MyPanel("Panel 5")

        lyt = QGridLayout(self)
        lyt.addWidget( self.panel1, 0,0, 2,1)
        lyt.addWidget( self.panel2, 0,1, 1,2)
        lyt.addWidget( self.panel3, 1,1, 1,1)
        lyt.addWidget( self.panel4, 2,0, 1,2)
        lyt.addWidget( self.panel5, 1,2, 2,1)

        # w.setChecked(True)
        # w.setName('My fancier panel')

    def createConnections(self):
        self.panel1.stateChanged.connect(self.on_stateChange)
        self.panel2.stateChanged.connect(self.on_stateChange)
        self.panel3.stateChanged.connect(self.on_stateChange)
        self.panel4.stateChanged.connect(self.on_stateChange)
        self.panel5.stateChanged.connect(self.on_stateChange)

    def on_stateChange(self):
        print('MyFancyPanel received a stateChange signal from {}')
        state = dict(
            panel1 = self.panel1.isChecked(),
            panel2 = self.panel2.isChecked(),
            panel3 = self.panel3.isChecked(),
            panel4 = self.panel4.isChecked(),
            panel5 = self.panel5.isChecked(),
        )
        print(state)
        msg = "Checked Panels: "
        for key in state:
            if state[key]:
                msg += ' ' + key

        self.newmessage.emit(msg)