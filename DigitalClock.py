import sys
import time
import threading

from PyQt5.QtGui import QFont, QFontDatabase
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QDesktopWidget
from PyQt5.QtCore import Qt, QTimer


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        #Getting Desktop Info
        desktop = QDesktopWidget()
        self.desktop = desktop
        desktop_width = desktop.screenGeometry().width()
        desktop_height = desktop.screenGeometry().height()

        #Setting Main Windows
        self.setGeometry(desktop_width//4,desktop_height//3,desktop_width//2,desktop_height//5)
        self.setFixedSize(desktop_width//2,desktop_height//5)
        self.text_label = QLabel("HH:MM:SS",self)

        self.init_ui()

        # Setting a timer to send a signal every second
        self.timer = QTimer()
        self.timer.timeout.connect(self.init_ui)
        self.timer.start(1000)

    def init_ui(self):
        #Setting up text label
        self.text_label.setGeometry(0,0,self.width(),self.height())
        self.text_label.setAlignment(Qt.AlignCenter)
        self.text_label.setFont(QFont("Roboto"))
        self.text_label.setStyleSheet("background-color: black;"
                                      "font-size: 175px;"
                                      "font-weight: bold;"
                                      "color: rgb(71, 223, 24)")
        current_time = time.strftime("%H:%M:%S")
        self.text_label.setText(current_time)







if __name__ == "__main__":

    app = QApplication(sys.argv)


    main_window = MainWindow()
    main_window.show()

    sys.exit(app.exec_())