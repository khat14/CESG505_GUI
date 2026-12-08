import sys
from PyQt6.QtWidgets import QApplication

from MyPanel import MyPanel as App
#from MyFancyPanel import MyFancyPanel as App
#from MyApplication import MyApplication as App


def main():
    app = QApplication(sys.argv)

    w = App()

    w.resize(1000, 800)
    w.move(200, 100)

    w.show()

    sys.exit(app.exec())


if __name__ == '__main__':
    main()
