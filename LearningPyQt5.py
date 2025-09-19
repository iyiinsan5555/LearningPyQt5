#This is going to be about GUI (Graphical User Interface)


import random
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton
from PyQt5.QtCore import Qt



class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.button = None
        self.int_label = None
        self.setGeometry(700,300,500,500)
        self.setWindowTitle("Python App")

        self.init_ui()

    def init_ui(self):
        self.button = QPushButton("Random Integer", self)
        self.button.setStyleSheet("font-size: 20px")
        self.button.setGeometry(150,150,200,200)
        self.button.setCheckable(True)
        self.button.clicked.connect(self.on_click)

        self.int_label = QLabel(self)
        self.int_label.setGeometry(0,350,500,150)
        self.int_label.setAlignment(Qt.AlignCenter)
        self.int_label.setStyleSheet("background-color: rgba(0,0,0,0.25);"
                                     "font-size:25px")


    def on_click(self):
        random_int = str(random.randint(-100,100))
        self.int_label.setText(random_int)



if __name__ == "__main__":
    app = QApplication(sys.argv)

    main_window = MainWindow()
    main_window.show()

    sys.exit(app.exec_())