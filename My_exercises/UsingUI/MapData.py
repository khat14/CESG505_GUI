"""
This is NOT a functioning code but rather a demonstration of strategies.
"""

import pandas as pd

from PyQt5.QtWidgets import QFileDialog

class MapData():

    def __init__(self):
        self.filename = ""
        self.Int = []
        self.Streets = []

    def load_file(self, filename):
        self.filename = filename

        if filename:
            xlsx = ....
            df = pd.read()

            self.Int = df[...]

            self.Streets = df[ .... ]

class Plotter(FigureCanvas):

    def __init__(self, parent=None):
        super().__init__(Figure())

        self.data = MapData()
        self.plot()

    def loadFile(self):

        ans = QFileDialog.getOpenFileName(self, 'Open map file', './Map.xlsx', "*.xlsx, *.xls")

        if ans[0]:
            self.filename = ans[0]
            self.data.load_file(self.filename)

    def plot(self):
        ax = self.figure.gca()
        ...
        ax.plot(self.data.Int['X'], self.data.Int['Y'])


