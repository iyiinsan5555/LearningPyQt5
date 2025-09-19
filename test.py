

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Programming")
        self.setGeometry(700,300, 500,500)

        label = QLabel("It's a label", self)
        label.setFont(QFont("Arial", 30))
        label.setGeometry(0,0,500,100)
        label.setStyleSheet("color: black;"
                            "background-color: gray;"
                            "font-style: italic")
        label.setAlignment(Qt.AlignCenter)


app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec_())