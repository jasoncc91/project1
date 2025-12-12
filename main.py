import sys
from PyQt6 import QtWidgets
from controller import *


def main() -> None:
    """Main function"""
    app = QtWidgets.QApplication(sys.argv)
    window = Grader()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
