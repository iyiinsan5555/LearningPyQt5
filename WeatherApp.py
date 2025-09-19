#Imports
import sys
import threading
import time

import requests
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QLineEdit
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon, QPixmap



class WeatherWidget(QWidget):
    def __init__(self):
        super().__init__()

        #creating gui elements
        self.text_box = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather",self)
        self.info_container = QWidget(self)
        self.info_label = QLabel("Info",self.info_container)
        self.image_label = QLabel("🌞",self.info_container)
        self.degree_label = QLabel("__°C",self.info_container)
        self.description_label = QLabel("Description",self.info_container)

        #setting up objects names
        self.text_box.setObjectName("text_box")
        self.get_weather_button.setObjectName("get_weather_button")
        self.info_container.setObjectName("info_container")
        self.info_label.setObjectName("info_label")
        self.image_label.setObjectName("image_label")
        self.degree_label.setObjectName("degree_label")
        self.description_label.setObjectName("description_label")


        self.init_ui()

    #Design gui elements
    def init_ui(self):
        self.setWindowTitle("Current Weather App by iyiinsan5555")
        screen_size = QApplication.primaryScreen().size()
        desktop_width, desktop_height = screen_size.width(), screen_size.height()
        self.setGeometry((desktop_width-self.width())//2,(desktop_height-self.height())//3,640,480)

        vbox = QVBoxLayout()
        vbox.addWidget(self.text_box)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.info_container)

        vbox2 = QVBoxLayout()
        vbox2.addWidget(self.info_label)
        vbox2.addWidget(self.image_label)
        vbox2.addWidget(self.degree_label)
        vbox2.addWidget(self.description_label)

        self.info_container.setLayout(vbox2)

        self.setLayout(vbox)

        #align elements
        self.text_box.setAlignment(Qt.AlignCenter)
        self.info_label.setAlignment(Qt.AlignCenter)
        self.image_label.setAlignment(Qt.AlignCenter)
        self.degree_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        print(self.geometry().width(), self.geometry().height())

        self.text_box.setPlaceholderText("Enter a city name")
        self.text_box.setFocusPolicy(Qt.ClickFocus)

        #stylesheet settings
        self.setStyleSheet("""
            QWidget#info_container {
                background-color: white;
            }
            QPushButton, QLabel, QLineEdit{
                font-size: 50px;
                margin: 5%;
            }
            QLabel#image_label {
                font-size: 150px
            }
            QLabel#degree_label {
                margin: 15%;
            }
            
        """)

        # on click events
        self.get_weather_button.clicked.connect(self.init_weather_info_to_gui)

    def get_weather_data(self): #will return weather data
        api_key = "73f167c47100eb7f02ce6eb6c728858d"

        city_name = self.text_box.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"

        response = requests.get(url)
        print(response.status_code)
        if response.status_code == 200:
            self.handle_errors(response.status_code)
            weather_data = response.json()
            return weather_data
        else:
            self.handle_errors(response.status_code)
            return None

    def show_errors(self, error_string): #will show any  error on info label
        self.info_label.setStyleSheet("font-size: 25px;"
                                      "font-style: italic")
        self.info_label.setText(error_string)
        timed_thread = threading.Thread(target=self.clear_after_5_sec)
        timed_thread.start()

    def clear_after_5_sec(self):
        self.get_weather_button.setEnabled(False)
        self.description_label.clear()
        self.image_label.clear()
        self.degree_label.clear()
        time.sleep(5)
        self.info_label.clear()
        self.info_label.setStyleSheet("font-size: 50px;"
                                      "font-style: normal")
        self.get_weather_button.setEnabled(True)

    def handle_errors(self, status_code): #will handle http errors with try _ expect blocks
        if 400 <= status_code < 500:
            if status_code == 400:
                self.show_errors("400 Bad Request: The server cannot process the request due to client error.")
            elif status_code == 401:
                self.show_errors("401 Unauthorized: Authentication required.")
            elif status_code == 403:
                self.show_errors("403 Forbidden: Access denied.")
            elif status_code == 404:
                self.show_errors("404 Not Found: Resource doesn’t exist.")
            else:
                self.show_errors(f"{status_code}: Client error.")
        elif 500 <= status_code < 600:
            if status_code == 500:
                self.show_errors("500 Internal Server Error: Unexpected condition on server.")
            elif status_code == 501:
                self.show_errors("501 Not Implemented: Server does not support this request.")
            elif status_code == 503:
                self.show_errors("503 Service Unavailable: Server is temporarily overloaded or down.")
            else:
                self.show_errors(f"{status_code}: Server error.")


    def init_weather_info_to_gui(self):

        weather_data = self.get_weather_data()
        print(weather_data)
        if not weather_data:
            return
        self.info_label.setText(weather_data["weather"][0]["main"].upper())
        self.degree_label.setText(f"{weather_data["main"]["temp"] - 273.15:.01f}°C")
        self.description_label.setText(weather_data["weather"][0]["description"].capitalize())

        #icon downloading and applying
        icon_code = weather_data["weather"][0]["icon"]
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@4x.png"

        icon_response = requests.get(icon_url)

        if icon_response.status_code == 200:
            pixmap = QPixmap()
            pixmap.loadFromData(icon_response.content)
            pixmap = pixmap.scaled(250,250,Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.FastTransformation)
            self.image_label.setScaledContents(False)
            self.image_label.clear()
            self.image_label.setPixmap(pixmap)
        else:
            self.handle_errors(icon_response.status_code)




if not __name__ == "__main__":
    sys.exit("Program didn't run on main.")
else:

    app = QApplication(sys.argv)
    weather_widget = WeatherWidget()
    weather_widget.show()

    sys.exit(app.exec_())
