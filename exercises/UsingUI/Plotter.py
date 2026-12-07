from PyQt6.QtWidgets import QSizePolicy

from matplotlib.backends.backend_qt5agg import  FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class Plotter(FigureCanvas):

    def __init__(self):
        self.figure = Figure()
        super().__init__(self.figure)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.clear()

    def _draw(self, ax):
        ax.set_title('Shapes')
        for obj in self.objects:
            obj.plot(ax)
        ax.set_aspect('equal')

    def plot(self):
        self._draw(self.figure.gca())
        self.draw()

    def addObject(self, obj):
        self.objects.append(obj)

    def clear(self):
        self.objects = []
        self.figure.clf()

    def on_exportPNG_clicked(self):
        self.export('png')

    def on_exportPDF_clicked(self):
        self.export('pdf')

    def export(self, extension):
        self._draw(self.figure.gca())
        filename = 'auto_export'+'.'+extension
        self.figure.savefig(filename)
