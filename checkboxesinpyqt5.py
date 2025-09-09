# import sys
# from PyQt5.QtWidgets import QApplication, QCheckBox, QMainWindow,QRadioButton,QButtonGroup, QLineEdit,QPushButton
# from PyQt5.QtCore import Qt
#
#
# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         # self.setWindowTitle("CheckBoxesInPyQt5")
#         self.setGeometry(700, 300, 600, 400)
#         self.line_edit = QLineEdit(self)
#         self.button = QPushButton("Submit", self)
#         self.initUI()
#
#         # self.radio1 = QRadioButton("Visa", self)
#         # self.radio2 = QRadioButton("Master", self)
#         # self.radio3 = QRadioButton("Gift", self)
#         # self.radio4 = QRadioButton("In - Store", self)
#         # self.radio5 = QRadioButton("Online", self)
#         # self.button_group1 = QButtonGroup(self)
#         # self.button_group2 = QButtonGroup(self)
#
#         # self.checkbox = QCheckBox("Do you like food?", self)
#
#
#
#         # self.radio1.setGeometry(0,0,300,50)
#         # self.radio2.setGeometry(0,50,300,50)
#         # self.radio3.setGeometry(0,100,300,50)
#         # self.radio4.setGeometry(0,150,300,50)
#         # self.radio5.setGeometry(0,200,300,50)
#         #
#         #
#         # self.setStyleSheet("QRadioButton{"
#         #                    "font-size:40px;"
#         #                    "font-family:Arial;"
#         #                    "padding: 10px;"
#         #                    "}")
#
#     #     self.button_group1.addButton(self.radio1)
#     #     self.button_group1.addButton(self.radio2)
#     #     self.button_group1.addButton(self.radio3)
#     #     self.button_group2.addButton(self.radio4)
#     #     self.button_group2.addButton(self.radio5)
#     #
#     #     self.radio1.toggled.connect(self.radio_button_changed)
#     #     self.radio2.toggled.connect(self.radio_button_changed)
#     #     self.radio3.toggled.connect(self.radio_button_changed)
#     #     self.radio4.toggled.connect(self.radio_button_changed)
#     #     self.radio5.toggled.connect(self.radio_button_changed)
#     #
#     # def radio_button_changed(self):
#     #     radio_button = self.sender()
#     #     if radio_button.isChecked():
#     #         print(f"{radio_button.text()} is selected")
#
#         # self.checkbox.setGeometry(10, 0, 500, 100)
#         # self.checkbox.setStyleSheet("font-size: 34px;"
#         #                             "font-family: sans-serif;")
#         # self.checkbox.setChecked(False)
#         # self.checkbox.stateChanged.connect(self.checkbox_changed)
#
#     # def checkbox_changed(self, state):
#     #     if state == Qt.Checked:
#     #         print("You like Food?")
#     #     else:
#     #         print("You don't like Food?")
#
#
# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())



import sys
from PyQt5.QtWidgets import QApplication, QCheckBox, QMainWindow, QRadioButton, QButtonGroup, QLineEdit, QPushButton
from PyQt5.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 600, 400)

        self.line_edit = QLineEdit(self)
        self.button = QPushButton("Submit", self)

        self.initUI()

    def initUI(self):
        self.line_edit.setGeometry(10, 10, 200, 40)
        self.button.setGeometry(210, 10, 200, 40)

        self.line_edit.setStyleSheet("font-size: 24px; font-family: sans-serif;")
        self.button.setStyleSheet("font-size: 24px; font-family: sans-serif;")
        self.line_edit.setPlaceholderText("Enter your name")

        # connect button to function
        self.button.clicked.connect(self.submit)

    def submit(self):
        print(self.line_edit.text())  # prints whatever was typed


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())