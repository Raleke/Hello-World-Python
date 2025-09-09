import sys

from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QPushButton,
                             QHBoxLayout, QVBoxLayout, QWidget, QGridLayout)
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My GUI")
        self.setGeometry(300, 300, 800, 600)
        self.setWindowIcon(QIcon("fingerprint.png"))
        self.button = QPushButton("CLICK ME ", self)
        self.label = QLabel("Hello", self)

        self.initUI()

        # label = QLabel("Welcome to PyQt5Gui!", self)
        # label.setFont(QFont("Arial", 20))
        # label.setGeometry(0, 0, 300, 100)
        # label.setStyleSheet("QLabel { color: #292929; "
        #                     "background-color: #6fdcf7;"
        #                     "font-style: italic;"
        #                     "font-weight: bold;"
        #                     "text-decoration: underline; }")

        # label.setAlignment(Qt.AlignTop)
        #label.setAlignment(Qt.AlignCenter | Qt.AlignVCenter)

        # pixmap = QPixmap("fingerprint.png")
        # label.setPixmap(pixmap)
        # label.setScaledContents(True)

        # label.setGeometry(0, 0, label.width(), label.height())

    def initUI(self):
        self.button.setGeometry(300, 300, 200, 200)
        self.button.setStyleSheet(
            "background-color: red; font-size: 34px;"
        )
        self.button.clicked.connect(self.on_click)

        self.label.setGeometry(60, 300, 200, 100)
        self.label.setStyleSheet("font-size: 54px;")

    def on_click(self):
         # print("Button clicked")
         # self.button.setText("Clicked")
         # self.button.setDisabled(True)
           self.label.setText("Goodbye!")



        # central_Widget = QWidget()
        # self.setCentralWidget(central_Widget)
        #
        # label1 = QLabel("Welcome to PyQt5Gui!", self)
        # label2 = QLabel("#2", self)
        # label3 = QLabel("#3", self)
        # label4 = QLabel("#4", self)
        # label5 = QLabel("#5", self)
        #
        # label1.setStyleSheet("QLabel { background-color: #292929; color: white; }")
        # label2.setStyleSheet("QLabel { background-color: yellow; }")
        # label3.setStyleSheet("QLabel { background-color: red; }")
        # label4.setStyleSheet("QLabel { background-color: purple; }")
        # label5.setStyleSheet("QLabel { background-color: green; }")

        # vbox = QVBoxLayout()
        #
        # vbox.addWidget(label1)
        # vbox.addWidget(label2)
        # vbox.addWidget(label3)
        # vbox.addWidget(label4)
        # vbox.addWidget(label5)
        #
        # grid = QGridLayout()
        #
        # grid.addWidget(label1, 0, 0)
        # grid.addWidget(label2, 0, 1)
        # grid.addWidget(label3, 0, 2)
        # grid.addWidget(label4, 0, 3)
        # grid.addWidget(label5, 0, 4)
        #
        # central_Widget.setLayout(grid)



def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()