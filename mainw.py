from PySide6.QtWidgets import QApplication
from mainwindow import MainWindow
import sys

app = QApplication(sys.argv)#this app is used in mainwindow.py

window = MainWindow(app)
window.show()

app.exec()