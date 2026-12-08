import sys
from PyQt6.QtWidgets import  QApplication
from MainWindow import *

def main():
    app = QApplication(sys.argv)
    w = MainWindow()
    sys.exit(app.exec())


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

