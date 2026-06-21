from PySide6.QtWidgets import QApplication
from qtextedit import Widget
import sys

app = QApplication(sys.argv)#this app is used in mainwindow.py

window = Widget()
window.show()

app.exec()