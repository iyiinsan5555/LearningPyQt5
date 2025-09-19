#Imports
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt, QTime, QTimer


class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Stopwatch by iyiinsan5555")

        self.timer_label = QLabel("00:00:00:00", self)
        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        self.reset_button = QPushButton("Reset", self)
        self.lap_button = QPushButton("Lap",self)

        hbox = QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)
        hbox.addWidget(self.lap_button)

        vbox = QVBoxLayout()
        vbox.addWidget(self.timer_label)
        vbox.addLayout(hbox)

        self.lab_list = QVBoxLayout()
        vbox.addLayout(self.lab_list)

        self.setLayout(vbox)

        self.init_ui()

        #Time and timer init
        self.time = QTime(0,0,0,0)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_timer_label)

        #Button Functions
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.lap_button.clicked.connect(self.add_lap)

        self.last_lab = None


    def init_ui(self):
        #desing gui elements
        self.timer_label.setAlignment(Qt.AlignCenter)

        self.setStyleSheet("""
            QPushButton,QLabel {
                font-family: Roboto;
            }
            
            QPushButton{
                font-size: 50px;
                font-weight: light;   
            }
            
            
            QLabel {
                font-size: 75px;
                font-weight: bold;
            }
        """)

    def update_timer_label(self):
        self.time = self.time.addMSecs(10)

        hour = self.time.hour()
        minute = self.time.minute()
        second = self.time.second()
        msec = self.time.msec() // 10

        time_string = f"{hour:02}:{minute:02}:{second:02}:{msec:02}"
        self.timer_label.setText(time_string)


    def start(self):
        self.timer.start(10)
        self.start_button.setEnabled(False)

    def stop(self):
        self.timer.stop()
        self.start_button.setEnabled(True)

    def reset(self):
        self.timer.stop()
        self.time = QTime(0,0,0,0)
        time_string = f"{self.time.hour():02}:{self.time.minute():02}:{self.time.second():02}:{self.time.msec():02}"
        self.timer_label.setText(time_string)
        self.start_button.setEnabled(True)

    def add_lap(self):
        if not self.timer_label.text() == "00:00:00:00":

            hour = self.time.hour()
            minute = self.time.minute()
            second = self.time.second()
            msec = self.time.msec() // 10
            lap_time = f"{hour}:{minute}:{second}:{msec}"

            if self.last_lab and self.last_lab.text() == f"Lap: {lap_time}":
                return

            new_lab_container = QWidget(self)
            new_lap_label = QLabel(f"Lap: {lap_time}", new_lab_container)
            new_lap_label.setStyleSheet("font-size: 25px;"
                                        "background-color: rgba(0,0,0,0.25);"
                                        "padding: 0 0 0 15px")
            delete_button_on_lap = QPushButton("Delete", new_lab_container)
            delete_button_on_lap.setStyleSheet("font-size: 15px;"
                                               "color: white;"
                                               "background-color: black;")
            delete_button_on_lap.clicked.connect(lambda :self.delete_lap(new_lab_container))
            hbox = QHBoxLayout()
            hbox.addWidget(new_lap_label)
            hbox.addWidget(delete_button_on_lap)
            new_lab_container.setLayout(hbox)

            self.lab_list.addWidget(new_lab_container)

            self.last_lab = new_lap_label


    def delete_lap(self,lap_container):
        self.lab_list.removeWidget(lap_container)
        lap_container.deleteLater()



if __name__ == "__main__":
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()

    sys.exit(app.exec_())